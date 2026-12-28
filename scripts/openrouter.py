"""Refresh the public daily archives. No third-party packages required."""
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = 'https://openrouter.ai/api/v1/datasets/rankings-daily'
DAY = timedelta(days=1)


def fetch(start, end, key):
    params = urlencode(dict(period='day', start_date=start, end_date=end))
    req = Request(API + '?' + params, headers={'Authorization': 'Bearer ' + key})
    for attempt in range(4):
        try:
            with urlopen(req, timeout=50) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise SystemExit(f'OpenRouter HTTP {exc.code}. Check key and quota.') from None
        except (URLError, TimeoutError):
            if attempt == 3:
                raise
        time.sleep(5 * 2**attempt)


def parse(payload, start, end, *, mirror=False):
    meta = payload['meta']
    stamp = meta['as_of']
    datetime.fromisoformat(stamp.replace('Z', '+00:00'))
    if meta['version'] != 'v1':
        raise ValueError('Unexpected dataset version')
    groups = {}
    for row in payload['data']:
        day, model, count = row['date'], row['model_permaslug'], row['total_tokens']
        if not start <= date.fromisoformat(day) <= end or not re.fullmatch('[A-Za-z0-9][A-Za-z0-9_.:~+/-]*', model) or not re.fullmatch('[0-9]+', count):
            raise ValueError('Invalid ranking row')
        models = groups.setdefault(day, {})
        if model in models:
            raise ValueError('Duplicate model')
        models[model] = count
    result = {}
    for day, models in groups.items():
        other = models.pop('other', None)
        if other is None or len(models) != 50 or sum(map(int, models.values())) == 0:
            raise ValueError(f'Incomplete day {day}')
        ranked = sorted(models.items(), key=lambda item: (-int(item[1]), item[0]))
        result[day] = dict(as_of=stamp, other=other, models=ranked)
    if not mirror and len(result) != (end-start).days + 1:
        raise ValueError('Missing UTC days. Keeping previous archive intact.')
    return result


MIRROR = 'https://raw.githubusercontent.com/IAPS-AI/OpenRouter-OS-Rankings/main/data'
FIRST = date(2025, 1, 1)


def read_year(year, end):
    with urlopen(f'{MIRROR}/rankings-{year}.json', timeout=60) as response:
        payload = json.load(response)
    result = parse(payload, date(year, 1, 1), min(end, date(year, 12, 31)), mirror=True)
    if not result:
        raise ValueError('Empty mirror data')
    return result


def update(path, today):
    key = os.getenv('OPENROUTER_API_KEY', '').strip()
    days = json.loads(path.read_text())['days']
    end = today - DAY
    for year in range(FIRST.year, end.year + 1):
        try:
            fresh = read_year(year, end)
        except (URLError, TimeoutError, ValueError, TypeError, KeyError) as exc:
            print(f'::warning::Mirror {year} unavailable ({type(exc).__name__})')
            if not key and (year == end.year or not any(d.startswith(str(year)) for d in days)):
                raise
            continue
        # Retain previous valid rows if a mirror refresh omits a day.
        days.update(fresh)
    if key and (not days or max(days) < str(end)):
        start = max(FIRST, end - 30*DAY)
        for d, record in parse(fetch(start, end, key), start, end).items():
            days.setdefault(d, dict(record, source='API'))
    latest = date.fromisoformat(max(days))
    if latest < end - 3*DAY:
        raise ValueError('No recent snapshot. Check upstream refresh history.')
    archive = {'days': dict(sorted(days.items()))}
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(archive, separators=(',', ':')) + '\n')
    tmp.replace(path)
    print(f'Snapshot through {latest}, {len(days)} UTC days, {(latest-FIRST).days+1-len(days)} gaps')


if __name__ == '__main__':
    update(Path(sys.argv[1]), datetime.now(timezone.utc).date())
