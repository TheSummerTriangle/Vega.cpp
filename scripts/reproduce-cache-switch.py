#!/usr/bin/env python3
"""Replay the retained synthetic cache-switch inputs against an isolated server."""
import argparse
import json
import math
import os
from pathlib import Path
import statistics
import time
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, ProxyHandler


def completion(opener, url, payload, key):
    headers = {'Content-Type': 'application/json'}
    if key:
        headers['Authorization'] = 'Bearer ' + key
    request = Request(url.rstrip('/') + '/completion',
                      json.dumps(dict(payload, stream=True, return_tokens=True)).encode(), headers)
    started = time.monotonic()
    content, tokens, final = '', [], None
    with opener.open(request, timeout=180) as response:
        for line in response:
            if not line.startswith(b'data: '):
                continue
            raw = line[6:].strip()
            if raw == b'[DONE]':
                break
            item = json.loads(raw)
            if 'error' in item:
                raise RuntimeError('Server returned a stream error')
            content += item.get('content', '')
            tokens.extend(item.get('tokens', []))
            if item.get('stop'):
                final = item
    if final is None or final.get('truncated'):
        raise RuntimeError('Incomplete or truncated response')
    timings = final['timings']
    if not tokens or len(tokens) != timings['predicted_n']:
        raise RuntimeError('Incomplete token collection, including EOS')
    if not all(math.isfinite(timings[k]) for k in ('prompt_per_second', 'predicted_per_second')):
        raise RuntimeError('Nonfinite server timing')
    return dict(content=content, tokens=tokens, timings=timings,
                wall_ms=1000 * (time.monotonic() - started))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', help='An isolated loopback server; never an occupied production slot')
    parser.add_argument('--output', type=Path, help='A new output directory')
    parser.add_argument('--describe', action='store_true', help='Describe fixtures without making requests')
    args = parser.parse_args()
    fixtures = json.loads((Path(__file__).resolve().parents[1] / 'evidence/cache-requests.json').read_text())['requests']
    if args.describe:
        print(json.dumps({'requests': len(fixtures), 'rounds': 4,
                          'prompt_characters': [len(r['prompt']) for r in fixtures]}))
        return
    if not args.url or not args.output:
        parser.error('--url and --output are required for execution')
    parsed = urlsplit(args.url)
    if parsed.scheme != 'http' or parsed.hostname not in ('127.0.0.1', 'localhost', '::1') or parsed.username or parsed.password:
        parser.error('Use a loopback HTTP URL without embedded credentials')
    args.output.mkdir(exist_ok=False, parents=True)
    opener = build_opener(ProxyHandler({}))
    rows, first = [], None
    for rep in range(4):
        for direction, payload in zip(('long', 'short'), fixtures):
            result = completion(opener, args.url, payload, os.environ.get('LLAMA_API_KEY', ''))
            if direction == 'long':
                if result['content'].strip() != '42':
                    raise RuntimeError('Retrieval answer mismatch')
                if first is None:
                    first = result
                elif result['tokens'] != first['tokens'] or result['timings']['prompt_n'] >= 128:
                    raise RuntimeError('Restore identity or prefix reuse failed')
            rows.append(dict(rep=rep, direction=direction, **result))
            with (args.output / 'requests.jsonl').open('a') as out:
                out.write(json.dumps(rows[-1]) + '\n')
    summary = {direction: {'warm_request_wall_ms': statistics.mean(
        r['wall_ms'] for r in rows if r['direction'] == direction and r['rep'] > 0)}
        for direction in ('long', 'short')}
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print('PASS: eight requests; exact retrieval and restored token identity')


if __name__ == '__main__':
    main()
