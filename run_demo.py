#!/usr/bin/env python3
"""run_demo.py - Safe dry-run wrapper for KScan project.
This script **does not perform any network operations**.
It only parses configuration files and prints what actions would be taken.
"""
import os, json, glob, argparse, pathlib

ROOT = pathlib.Path(__file__).resolve().parent

def load_json(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        return None

def find_configs():
    configs = list(ROOT.glob('*.json')) + list(ROOT.glob('**/*.json'))
    # deduplicate and keep readable paths
    paths = sorted({p.resolve() for p in configs})
    return paths

def summarize():
    print('\nKScan SAFE DRY-RUN SUMMARY')
    print('Project root:', ROOT)
    print('\nDetected JSON config files:')
    configs = find_configs()
    if not configs:
        print('  - none found')
    for c in configs:
        print('  -', c)
        data = load_json(c)
        if isinstance(data, dict):
            keys = ', '.join(list(data.keys())[:10])
            print(f'     top-level keys: {keys}')
    # Look for common script names
    print('\nDetected scripts (listing *.py near root):')
    for p in sorted(ROOT.glob('*.py')):
        if p.name == 'run_demo.py': continue
        print('  -', p.name)
    print('\nNote: This dry-run will NOT execute any scripts or network actions.')
    print('If you are ready to run real scans, review each script and run them within an isolated environment.')

def main():
    parser = argparse.ArgumentParser(description='KScan safe dry-run')
    parser.add_argument('--list-configs', action='store_true', help='List discovered JSON configs')
    args = parser.parse_args()
    summarize()
    if args.list_configs:
        for p in find_configs():
            print('\n=====', p)
            try:
                print(json.dumps(load_json(p), indent=2)[:2000])
            except Exception:
                print('  (could not pretty-print)')

if __name__ == '__main__':
    main()
