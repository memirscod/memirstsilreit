# Tierly public build: src/ (readable) -> dist/ (minified, for GitHub Pages)
# Usage: python build.py   (needs Node: uses `npx esbuild`)
import re, subprocess, shutil, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, DIST = os.path.join(ROOT, 'src'), os.path.join(ROOT, 'dist')
ESB = ['npx', '--yes', 'esbuild']
BAN = '/*! © 2026 Tierly by memirs. All rights reserved. */'

def esb(code, loader):
    r = subprocess.run(ESB + ['--minify', '--loader=' + loader, '--legal-comments=none', '--log-level=error'],
                       input=code.encode(), capture_output=True, shell=(os.name == 'nt'))
    if r.returncode:
        sys.exit(r.stderr.decode())
    return r.stdout.decode().strip()

src = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
out = re.sub(r'<style>([\s\S]*?)</style>', lambda m: '<style>' + esb(m.group(1), 'css') + '</style>', src)
out = re.sub(r'<script>([\s\S]*?)</script>', lambda m: '<script>' + BAN + esb(m.group(1), 'js') + '</script>', out)
out = re.sub(r'<!--(?! ©)[\s\S]*?-->', '', out)
out = re.sub(r'>\s*\n\s*<', '><', out)

os.makedirs(DIST, exist_ok=True)
open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8').write(out)
open(os.path.join(DIST, 'sw.js'), 'w', encoding='utf-8').write(
    BAN + esb(open(os.path.join(SRC, 'sw.js'), encoding='utf-8').read(), 'js'))
for f in ['manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png']:
    shutil.copy(os.path.join(SRC, f), os.path.join(DIST, f))
print('dist built:', len(src), '->', len(out), 'bytes')
