#!/usr/bin/env python3
"""扫描 ccui_packs：提取 UIScript 名字、mainscreen 相关名字；并用 bplist.py 读图集帧。"""
import os, re, sys

def scan(packs_dir):
    scripts, mains = set(), set()
    for dp, _, fs in os.walk(packs_dir):
        for f in fs:
            if not f.endswith('.3'):
                continue
            b = open(os.path.join(dp, f), 'rb').read()
            for m in re.findall(rb'UIScript/[A-Za-z0-9_./\-]+\.(?:plist|csb)', b):
                scripts.add(m.decode())
            for m in re.findall(rb'[A-Za-z0-9_./\-]*(?:mainscreen|main_city|maincity)[A-Za-z0-9_./\-]*', b):
                mains.add(m.decode())
    return sorted(scripts), sorted(mains)

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'packs')
    s, m = scan(root)
    print('\n'.join(s))
    print('---', len(s), 'scripts,', len(m), 'mainscreen names', file=sys.stderr)
