#!/usr/bin/env python3
"""Install Google Tag Manager (container GTM-P246GBNJ) and the click-event script on every page, exactly once.
  head part  (_tools/analytics_head.html)  -> immediately after <head>
  body part  (_tools/analytics_body.html)  -> immediately after the opening <body> tag (noscript fallback)
Any earlier copy (marked by the comments, or the older plain snippet) is removed first, so this is safe to re-run
after any rebuild and can never create duplicates.   Usage: python3 _tools/inject_analytics.py [folder]"""
import glob, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..')
HEAD = open(os.path.join(here, 'analytics_head.html')).read().strip()
BODY = open(os.path.join(here, 'analytics_body.html')).read().strip()
OLD_HEAD = [
  r'<!-- Google Tag Manager -->.*?<!-- End Google Tag Manager -->\n?(<!-- Click events -->.*?<!-- End Click events -->\n?)?',
  r'<script async src="https://www\.googletagmanager\.com/gtm\.js\?id=GTM-P246GBNJ"></script>\n<script>\n  window\.dataLayer.*?gtag\(\'js\', new Date\(\)\);\n</script>\n<script>\n  /\* Click events.*?\}, true\);\n</script>\n?',
]
OLD_BODY = r'<!-- Google Tag Manager \(noscript\) -->.*?<!-- End Google Tag Manager \(noscript\) -->\n?'
for f in sorted(glob.glob(os.path.join(root, '**', '*.html'), recursive=True)):
    if '/_tools/' in f or '/node_modules/' in f or '/.git/' in f: continue
    h = open(f, encoding='utf-8').read()
    if '<head>' not in h: print('skip', f); continue
    for pat in OLD_HEAD: h = re.sub(pat, '', h, flags=re.S)
    h = re.sub(OLD_BODY, '', h, flags=re.S)
    h = h.replace('<head>', '<head>\n' + HEAD, 1)
    h, n = re.subn(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + BODY, h, count=1)
    assert n == 1, f
    assert h.count('GTM-P246GBNJ') == 2, (f, h.count("GTM-P246GBNJ"))  # head script + noscript iframe, nothing else
    open(f, 'w', encoding='utf-8').write(h); print('ok', f)
