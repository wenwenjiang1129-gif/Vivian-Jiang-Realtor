#!/usr/bin/env python3
"""Put the Google Tag Manager snippet (_tools/analytics_snippet.html) immediately after <head> in every
page, once. Safe to re-run after any rebuild: pages that already have it are skipped.
Usage: python3 _tools/inject_analytics.py [folder]   (default: repo root)"""
import glob, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..')
snip = open(os.path.join(os.path.dirname(__file__), 'analytics_snippet.html')).read().strip()
for f in sorted(glob.glob(os.path.join(root, '**', '*.html'), recursive=True)):
    if '/_tools/' in f or '/node_modules/' in f: continue
    h = open(f, encoding='utf-8').read()
    if 'GTM-P246GBNJ' in h or '<head>' not in h: print('skip', f); continue
    open(f, 'w', encoding='utf-8').write(h.replace('<head>', '<head>\n' + snip, 1)); print('added', f)
