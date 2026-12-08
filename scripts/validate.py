# -*- coding: utf-8 -*-
import glob, os, re, sys
from html.parser import HTMLParser

errors = []
warnings = []
files = sorted(glob.glob('*.html'))
print('HTML files:', len(files))

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
OPTIONAL = {'html','head','body','li','p','td','th','tr','option','thead','tbody','tfoot','colgroup'}

class Checker(HTMLParser):
    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.name = name
        self.stack = []
        self.ids = {}
        self.links = []
        self.imgs = []
        self.title = ''
        self.in_title = False
        self.h1 = 0
        self.meta_desc = 0
        self.canonical = 0
        self.favicon = 0
        self.charset = 0
        self.lang = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if tag == 'meta' and a.get('charset'):
            self.charset += 1
        if tag == 'meta' and (a.get('name') == 'description'):
            self.meta_desc += 1
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical += 1
        if tag == 'link' and 'icon' in (a.get('rel') or ''):
            self.favicon += 1
        if tag == 'h1':
            self.h1 += 1
        if tag == 'title':
            self.in_title = True
        if 'id' in a and a['id']:
            if a['id'] in self.ids:
                errors.append(f'{self.name}: duplicate id #{a["id"]}')
            self.ids[a['id']] = True
        if tag == 'a' and a.get('href'):
            self.links.append(a['href'])
        if tag == 'img':
            self.imgs.append(a)
            if 'alt' not in a:
                warnings.append(f'{self.name}: img without alt {a.get("src")}')
        if tag not in VOID and tag not in OPTIONAL:
            self.stack.append(tag)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()
    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if tag in VOID:
            return
        if tag in OPTIONAL:
            return
        if tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                bad = self.stack.pop()
                warnings.append(f'{self.name}: unclosed <{bad}> before </{tag}>')
            if self.stack:
                self.stack.pop()
        else:
            warnings.append(f'{self.name}: stray </{tag}>')
    def handle_data(self, data):
        if self.in_title:
            self.title += data

parsed = {}
for f in files:
    s = open(f, encoding='utf-8').read()
    if re.search(r'\?{3,}', s):
        errors.append(f'{f}: mojibake ??? run')
    if '\ufffd' in s:
        errors.append(f'{f}: replacement char U+FFFD')
    p = Checker(f)
    p.feed(s)
    p.close()
    parsed[f] = p
    if p.stack:
        warnings.append(f'{f}: unclosed tags {p.stack}')
    if not p.charset:
        errors.append(f'{f}: missing charset')
    if not p.title.strip():
        errors.append(f'{f}: empty title')
    if p.h1 == 0:
        warnings.append(f'{f}: no h1')
    if p.h1 > 1:
        warnings.append(f'{f}: {p.h1} h1 elements')
    if f not in ('services.html',):
        if p.meta_desc == 0:
            errors.append(f'{f}: missing meta description')
        if p.canonical == 0:
            errors.append(f'{f}: missing canonical')
        if p.favicon == 0:
            errors.append(f'{f}: missing favicon')
    if p.lang != 'uk':
        warnings.append(f'{f}: html lang={p.lang}')

# link check
local_files = set(files) | {'style.css', 'script.js'}
for f, p in parsed.items():
    for href in p.links:
        if href.startswith(('http://', 'https://', 'mailto:', 'tel:', '#', 'javascript:')):
            continue
        target = href.split('#')[0].split('?')[0]
        if not target:
            continue
        if target.startswith('assets/') or target.endswith(('.css', '.js', '.png', '.svg', '.jpg', '.webp', '.ico', '.xml', '.txt', '.pdf')):
            if not os.path.exists(target):
                errors.append(f'{f}: missing asset {target}')
            continue
        if not os.path.exists(target):
            errors.append(f'{f}: broken link {href}')
    # hash links
    for href in p.links:
        if href.startswith('#') and len(href) > 1:
            if href[1:] not in p.ids:
                warnings.append(f'{f}: #anchor not found {href}')

# language attribute consistency in nav
for f in files:
    s = open(f, encoding='utf-8').read()
    nav = re.search(r'<nav[^>]*class="menu".*?</nav>', s, re.S)
    if nav:
        n = nav.group(0)
        for item in ['index.html', 'about.html', 'skills.html', 'projects.html', 'tools.html', 'learning.html', 'blog.html', 'resources.html', 'contacts.html']:
            if f'"{item}"' not in n:
                errors.append(f'{f}: nav missing {item}')

# print
print('\n=== ERRORS ===')
for e in errors:
    print('ERR', e)
print('total errors:', len(errors))
print('\n=== WARNINGS ===')
for w in warnings[:80]:
    print('WARN', w)
print('total warnings:', len(warnings))
sys.exit(1 if errors else 0)
