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


def parse(payload, start, end):
    meta = payload['meta']
    stamp = meta['as_of']
    datetime.fromisoformat(stamp.replace('Z', '+00:00'))
    if meta['version'] != 'v1':
        raise ValueError('Unexpected dataset version')
    groups = {}
    for row in payload['data']:
        day, model, count = row['date'], row['model_permaslug'], row['total_tokens']
        if not start <= date.fromisoformat(day) <= end or not model or not re.fullmatch('[0-9]+', count):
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
    if len(result) != (end-start).days + 1:
        raise ValueError('Missing UTC days. Keeping previous archive intact.')
    return result


def update(path, today):
    key = os.getenv('OPENROUTER_API_KEY', '').strip()
    if not key:
        raise SystemExit('Set OPENROUTER_API_KEY in Settings > Secrets and variables > Actions, then run this workflow.')
    days = json.loads(path.read_text())['days']
    end = today - DAY
    # Catch up after missed runs and refresh the last month for revisions.
    start = min(end - 30*DAY, date.fromisoformat(max(days)) + DAY if days else end)
    while start <= end:
        last = min(start + 30*DAY, end)
        days.update(parse(fetch(start, last, key), start, last))
        start = last + DAY
        if start <= end:
            time.sleep(3)
    archive = {'days': {d: days[d] for d in sorted(days)[-365:]}}
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(archive, separators=(',', ':')) + '\n')
    tmp.replace(path)
    print(f'Published snapshot through {end}, {len(archive["days"])} UTC days')


if __name__ == '__main__':
    update(Path(sys.argv[1]), datetime.now(timezone.utc).date())
