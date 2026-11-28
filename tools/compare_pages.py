"""compare_pages.py BASE_URL OUT_DIR [--compare OTHER_DIR] [page...]: every page of the site (each index.html and
404.html, and the book's contents and one chapter) captured by Edge, headless, at 390, 1024 and 1440 pixels wide in
light and dark, in a window 9000 pixels tall (the whole page). With --compare, each picture is compared with the one of
the same name in OTHER_DIR, pixel for pixel, and those that differ are listed with the box that differs.

    python tools/compare_pages.py http://localhost:8091/ before
    python tools/compare_pages.py http://localhost:8090/ after --compare before

Run from the site's folder. api.github.com is made unreachable (site.js's live figures change between runs) and
motion reduced (the cursor's blink). Needs Pillow for --compare. See STYLE-GUIDE.md, "Checking a page"."""
import concurrent.futures
import os
import subprocess
import sys
import tempfile

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
WIDTHS = [390, 1024, 1440]
SCHEMES = ['light', 'dark']
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def all_pages():
    pages = ['', '404.html']
    for root, dirs, files in os.walk(SITE):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in ('assets', 'tools'))
        rel = os.path.relpath(root, SITE).replace(os.sep, '/')
        if rel.startswith('pico-computer-3/book'):
            continue
        if rel != '.' and 'index.html' in files:
            pages.append(rel + '/')
    return pages + ['pico-computer-3/book/index.html',
                    'pico-computer-3/book/10-chapter-10-collections-lists-tuples-and-dictionaries.html']


def name(page, w, scheme):
    return '%s_%d_%s.png' % ((page.strip('/').replace('/', '_').replace('.html', '') or 'home'), w, scheme)


def shot(base, out, job):
    page, w, scheme = job
    path = os.path.abspath(os.path.join(out, name(page, w, scheme)))
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--user-data-dir=' + profile,
                        # (Blink's preferredColorScheme: 0 dark, 1 light)
                        '--blink-settings=preferredColorScheme=%d' % (0 if scheme == 'dark' else 1),
                        '--host-resolver-rules=MAP api.github.com 0.0.0.0', '--force-prefers-reduced-motion',
                        '--window-size=%d,9000' % w, '--virtual-time-budget=10000', '--screenshot=' + path,
                        base + page], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    return path


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    compare = sys.argv[sys.argv.index('--compare') + 1] if '--compare' in sys.argv else None
    if compare in args:
        args.remove(compare)
    base, out = args[0].rstrip('/') + '/', args[1]
    pages = args[2:] or all_pages()
    os.makedirs(out, exist_ok=True)
    jobs = [(p, w, s) for p in pages for w in WIDTHS for s in SCHEMES]
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda j: shot(base, out, j), jobs))
    print('%d pictures in %s' % (len(jobs), out))
    if compare:
        from PIL import Image, ImageChops
        differ = 0
        for job in jobs:
            n = name(*job)
            a = Image.open(os.path.join(out, n)).convert('RGB')
            b = Image.open(os.path.join(compare, n)).convert('RGB')
            box = ImageChops.difference(a, b).getbbox() if a.size == b.size else 'sizes %s and %s' % (a.size, b.size)
            if box:
                differ += 1
                print('differs:', n, box)
        print('%d of %d differ' % (differ, len(jobs)))


if __name__ == '__main__':
    main()
