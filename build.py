#!/usr/bin/env python3
"""Builds the installable, offline copy of Survival app from src/ into docs/.

Run:  python3 build.py
Needs Python 3.8 or later and nothing else.
"""
import base64
import hashlib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC, OUT = ROOT / 'src', ROOT / 'docs'
ASSETS = SRC / 'assets'
# Where the site is hosted. Shared links need the full address to show their picture.
SITE = 'https://deccyf.github.io/Decs-survival-app/'
TITLE = 'Survival app'
ABOUT = 'Plans, first aid and survival skills for our group. Works with no signal once it’s on your phone.'
# Name in src/ -> name people see when they open it for printing
PDFS = {
    'first-aid-cards.pdf': 'First aid cards.pdf',
    'no-help-cards.pdf': 'No help coming cards.pdf',
    'survival-cards.pdf': 'Survival cards.pdf',
    'home-cards.pdf': 'Home cards.pdf',
}

SERVICE_WORKER = """// Keeps the whole app on the device. The version changes with each new build.
const V='survival-%s',P='survival-art',F=%s;
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('survival-')&&x!==V&&x!==P).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;if(u.pathname.includes('/art/'))return e.respondWith(caches.open(P).then(c=>c.match(u.origin+u.pathname).then(r=>r||fetch(e.request))));e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)).catch(()=>caches.match('index.html')))});
"""


def main():
    page = (SRC / 'index.html').read_text(encoding='utf-8')

    # Put the font in the page, and mark it as the offline copy
    font = base64.b64encode((ASSETS / 'archivo.woff2').read_bytes()).decode()
    head = (
        '<meta name="robots" content="noindex,nofollow">'
        f'<meta name="description" content="{ABOUT}">'
        f'<meta property="og:type" content="website"><meta property="og:title" content="{TITLE}">'
        f'<meta property="og:description" content="{ABOUT}"><meta property="og:url" content="{SITE}">'
        f'<meta property="og:image" content="{SITE}preview.jpg">'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        '<meta property="og:image:alt" content="A house cut open, with a sick room, a workshop and a cellar full of jars">'
        '<meta name="twitter:card" content="summary_large_image">'
        '<meta name="theme-color" content="#14293b">'
        '<link rel="manifest" href="manifest.webmanifest">'
        '<link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="Survival">'
        '<style>@font-face{font-family:Archivo;font-weight:400 900;font-stretch:62% 125%;'
        f"src:url(data:font/woff2;base64,{font}) format('woff2')}}</style>"
        '<script>window.OFFLINE=1</script>'
    )
    page, n = re.subn(r'<link rel="stylesheet"[^>]*>', lambda _: head, page)
    if n != 1:
        raise SystemExit(f'Expected one stylesheet link in src/index.html, found {n}')

    # Put every script in the page, in the order index.html loads them
    def inline(match):
        code = (SRC / match.group(1)).read_text(encoding='utf-8')
        return '<script>' + code.replace('</script', '<\\/script') + '</script>'

    page, n = re.subn(r'<script src="([\w.-]+\.js)"></script>', inline, page)

    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    (OUT / 'index.html').write_text(page, encoding='utf-8')
    for name in ('icon-192.png', 'icon-512.png', 'preview.jpg', 'READ ME FIRST.txt'):
        shutil.copy(ASSETS / name, OUT / name)
    for source, name in PDFS.items():
        shutil.copy(SRC / source, OUT / name)
    shutil.copytree(SRC / 'photos', OUT / 'photos')
    shutil.copytree(SRC / 'art', OUT / 'art')  # the page saves these on the device itself, a few at a time
    (OUT / '.nojekyll').touch()  # tells GitHub Pages to serve the files as they are

    icons = [
        {'src': f'icon-{size}.png', 'sizes': f'{size}x{size}', 'type': 'image/png', 'purpose': purpose}
        for size in (192, 512) for purpose in ('any', 'maskable')
    ]
    manifest = {
        'name': 'Survival app', 'short_name': 'Survival', 'id': './', 'start_url': './', 'scope': './',
        'display': 'standalone', 'background_color': '#14293b', 'theme_color': '#14293b', 'icons': icons,
    }
    (OUT / 'manifest.webmanifest').write_text(json.dumps(manifest, indent=1), encoding='utf-8')

    # A new version name makes installed copies fetch the update
    files = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', *PDFS.values(),
             *(f'photos/{p.name}' for p in sorted((SRC / 'photos').glob('*.webp')))]
    digest = hashlib.md5(page.encode())
    for photo in sorted((SRC / 'photos').glob('*.webp')):
        digest.update(photo.read_bytes())
    for source in PDFS:
        digest.update((SRC / source).read_bytes())
    (OUT / 'sw.js').write_text(SERVICE_WORKER % (digest.hexdigest()[:8], json.dumps(files)), encoding='utf-8')
    print(f'Built docs/ from {n} scripts: index.html is {len(page.encode()) // 1024} KB')


if __name__ == '__main__':
    main()
