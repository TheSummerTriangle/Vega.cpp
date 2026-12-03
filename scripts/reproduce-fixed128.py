#!/usr/bin/env python3
"""Replay exact fixed128 request inputs on an already supervised isolated server."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
from urllib.parse import urlsplit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--populated', type=int, choices=(8192, 32768), required=True)
    args = parser.parse_args()
    u = urlsplit(args.url)
    if u.scheme != 'http' or u.hostname not in ('localhost', '127.0.0.1', '::1') or u.username or u.password:
        parser.error('Use a loopback HTTP URL without embedded credentials')
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location('cache_replay', root / 'scripts/reproduce-cache-switch.py')
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    fixtures = json.loads((root / 'evidence/fixed128-inputs.json').read_text())
    args.output.mkdir(exist_ok=False, parents=True)
    opener = helper.build_opener(helper.ProxyHandler({}))
    for fixture in fixtures:
        if fixture['populated'] != args.populated:
            continue
        result = helper.completion(opener, args.url, fixture['request'], os.environ.get('LLAMA_API_KEY', ''))
        if result['timings']['predicted_n'] != 128 or result['timings']['prompt_n'] != args.populated:
            raise RuntimeError('Fixed output or fresh prompt population mismatch')
        if result['tokens'] != fixture['expected_tokens']:
            raise RuntimeError('Retained output token mismatch; investigate before comparing performance')
        with (args.output / 'requests.jsonl').open('a') as out:
            out.write(json.dumps(dict(populated=args.populated, rep=fixture['rep'], **result)) + '\n')
    print('PASS: two exact fixed128 responses with fresh input population')


if __name__ == '__main__':
    main()
