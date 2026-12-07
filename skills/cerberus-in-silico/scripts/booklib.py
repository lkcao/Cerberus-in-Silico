#!/usr/bin/env python3
"""Reference-book library for the method review (Cerberus in Silico).

The library lives in $CERBERUS_BOOKS (default ~/.claude/reference_books):
  pdf/<book>.pdf            the books
  md/<book>/<nnn>_<slug>.md one file per section, with <!-- p.N --> page markers (N = PDF page)
  index/<book>.md           one line per section file: pages, ~tokens, title, sub-headings
  INDEX.md                  all books with their chapters (the only index a reader loads whole)
  METHOD_ROUTES.md          method -> section files (start here; never read a book front to back)
  cards/<method>.md         principle cards: distilled, quote-verified, reused across projects

  build [BOOK_ID ...]       split pdf/*.pdf into section files and write all indexes; with ids (e.g. ETM), only
                            those books are (re)built and the others are left as they are
  find <term> [...] [-n N]  rank section files for the terms (titles first, then text); prints
                            path, pages, ~tokens. Costs no model tokens: run it instead of reading.
  routes                    rebuild METHOD_ROUTES.md
  verify <card.md> [...]    check every citation  [<book>/<file>.md p.N] "quote"  against the page
  cards                     list existing cards (method, file, principles, date)
  catalog [FIELD|all]       the books and official documentation this library can hold (catalog.json): id, licence,
                            whether it is installed here; with a field (stats econ causal ml bayes networks text
                            health) the two or three starter books for it. Openly licensed titles ship with the
                            repository; the others are fetched to this machine.
  add <file> [ID] ["citation"]   add a document of your own (a textbook chapter, a method paper, a package manual,
                            lab guidelines; PDF, Markdown or plain text) and split it into section files. It stays on
                            this machine. Costs no model tokens. Cards are written from it when a method needs one.
  fetch <ID> [...]          download a catalog entry from its official source to this machine and split it into
                            section files (PDF books and manuals; HTML documentation pages). An entry without a
                            direct link prints where to download it by hand and the file name to save it under.
"""
import os, re, sys, glob, json, collections, unicodedata

if os.name == 'nt' and not sys.flags.utf8_mode:   # Windows: read and write the library as UTF-8 (see cert.py)
    import subprocess; sys.exit(subprocess.call([sys.executable, '-X', 'utf8'] + sys.argv))
if os.name == 'nt': sys.stdout.reconfigure(newline='\n')   # bash reads these lines; it would keep a carriage return

LIB = os.environ.get('CERBERUS_BOOKS') or os.path.expanduser('~/.claude/reference_books')

BOOKS = {}  # file stem -> (short id, citation), filled from catalog.json below

HERE = os.path.dirname(os.path.abspath(__file__))
def load_catalog():
    try: return json.load(open(os.path.join(HERE, 'catalog.json'), encoding='utf-8'))
    except (OSError, ValueError): return {'books': [], 'starters': {}, 'languages': {}}
CAT = load_catalog()
BOOKS.update({b['stem']: (b['id'], b['cite']) for b in CAT['books'] if b.get('stem')})
ENTRY = {b['id']: b for b in CAT['books']}
UA = 'Mozilla/5.0 (generic-client)'
LOCAL = os.path.join(LIB, 'local_documents.json')   # documents the user added: file stem -> [id, citation]
def local_docs():
    try: return json.load(open(LOCAL, encoding='utf-8'))
    except (OSError, ValueError): return {}
BOOKS.update({k: tuple(v) for k, v in local_docs().items()})

def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = s.replace('­', '').replace('ﬁ', 'fi').replace('ﬂ', 'fl')
    s = re.sub(r'-\s*\n\s*', '', s)                    # hyphenation at line ends
    s = re.sub(r'[^a-z0-9]+', ' ', s.lower())
    return ' '.join(s.split())

def slug(s, n=48):
    return re.sub(r'[^a-z0-9]+', '_', norm(s))[:n].strip('_') or 'section'

SEC = re.compile(r'^\s*(\d{1,2})\.(\d{1,2})\s+([A-Z][^\n]{2,90})$')

def headings_from_text(doc):
    """Books without bookmarks: accept 'c.s Title' lines that continue the numbering in order."""
    out = []; last = (0, 0)
    for i in range(len(doc)):
        lines = doc[i].get_text().split('\n')
        cand = [SEC.match(l) for l in lines]; cand = [m for m in cand if m]
        if len(cand) >= 6: continue                    # contents pages
        for m in cand:
            c, s, t = int(m.group(1)), int(m.group(2)), m.group(3).strip()
            if re.search(r'\.{3,}|\s\d+$', t): continue
            ok = (c == last[0] and s == last[1] + 1) or (c == last[0] + 1 and s == 1) or (last == (0, 0) and s == 1 and c <= 2)
            if ok: out.append((2, f'{c}.{s} {t}', i + 1)); last = (c, s)
    return out

RUN = re.compile(r'^\s*(\d{1,2})\.(\d{1,2})\.\s+([A-Z][^a-z\n]{3,90})$')

def headings_from_running_heads(doc):
    """Books whose only section marks are running heads 'c.s. TITLE' at the top of pages."""
    out = []; last = (0, 0)
    for i in range(len(doc)):
        top = [l for l in doc[i].get_text().split('\n') if l.strip()][:4]
        for l in top:
            m = RUN.match(l)
            if m and (int(m.group(1)), int(m.group(2))) > last and int(m.group(1)) - last[0] <= 1:
                last = (int(m.group(1)), int(m.group(2)))
                out.append((2, f'{last[0]}.{last[1]} {m.group(3).strip().capitalize()}', max(1, i)))   # head appears a page after the start
    return out

HEAD = re.compile(r'^(\[[A-Z]+\] \d+ \S.{2,80}|\S.{0,40} \u2014 \S.{2,80})$')

def headings_from_page_heads(doc):
    """Manuals whose bookmarks point outside the file (Stata): the first line of each page is a running head,
    'entry \u2014 Title 123' or '[U] 12 Title 123'; a new head starts a new section."""
    out = []; last = None
    for i in range(len(doc)):
        top = next((l.strip() for l in doc[i].get_text().split('\n') if l.strip()), '')
        h = re.sub(r'\s+(\d+|[ivxl]+)$', '', top)
        if HEAD.match(h) and h != last: out.append((1, h, i + 1)); last = h
    return out

def units_for(doc):
    toc = [(l, t.strip(), max(1, p)) for l, t, p in doc.get_toc() if p > 0]
    if len(toc) < 8: toc = headings_from_text(doc)
    if len(toc) < 8: toc = headings_from_running_heads(doc)
    if len(toc) < 8: toc = headings_from_page_heads(doc)
    if not toc: units = [dict(path='(whole document)', start=1, end=len(doc), subs=[], top=True)]
    else:
        levels = sorted({l for l, _, _ in toc}); depth = levels[0]
        for L in levels:                                   # deepest split whose sections average >= 2.5 pages
            if sum(1 for l, _, _ in toc if l <= L) <= max(8, len(doc) / 2.2): depth = L
        units = []; stack = {}
        for l, t, p in toc:
            if l <= depth:
                stack = {k: v for k, v in stack.items() if k < l}; stack[l] = t
                units.append(dict(path=' > '.join(stack[k] for k in sorted(stack)), start=p, subs=[], top=(l == levels[0])))
            elif units: units[-1]['subs'].append(t)
        if units[0]['start'] > 1: units.insert(0, dict(path='Front matter', start=1, subs=[], top=True))
        for a, b in zip(units, units[1:] + [None]):
            a['end'] = max(a['start'], b['start']) if b else len(doc)   # shared boundary page goes to both
    out = []
    for u in units:                                    # no file longer than ~14 pages: cut long sections into 10-page parts
        n = u['end'] - u['start'] + 1
        if n <= 14: out.append(u); continue
        k = -(-n // 10)
        for j in range(k):
            out.append(dict(u, path=f'{u["path"]} (part {j + 1}/{k})', start=u['start'] + 10 * j, end=min(u['end'], u['start'] + 10 * j + 9),
                            subs=u['subs'] if j == 0 else [], top=u.get('top') and j == 0))
    return out

def _fitz():
    try: import pymupdf as fitz
    except ImportError:
        try: import fitz
        except ImportError: sys.exit('PyMuPDF is needed to split PDFs: run  bash <skill>/scripts/setup.sh deps  (or: pip install pymupdf)')
    return fitz

INDEX_HEAD = ('# Reference library index\n\nRoot: `$CERBERUS_BOOKS` (default `~/.claude/reference_books`). Section files are under `md/<book>/`; '
              'the per-section list of a book is `index/<book>.md`. Find sections with `booklib.py find <terms>`; do not read a book through.\n')

def write_index(new):
    """INDEX.md = the entries already there, with the (re)built ones replaced or added; an entry whose section list
    (index/<id>.md) is gone is dropped. Books that are not rebuilt in this call are never touched."""
    f = os.path.join(LIB, 'INDEX.md'); old = collections.OrderedDict()
    if os.path.exists(f):
        for blk in re.split(r'\n(?=## )', open(f, encoding='utf-8').read())[1:]: old[blk.split(' ', 2)[1]] = blk.strip('\n')
    for k, v in new.items(): old[k] = v.strip('\n')
    keep = [v for k, v in old.items() if os.path.exists(os.path.join(LIB, 'index', f'{k}.md'))]
    open(f, 'w', encoding='utf-8').write(INDEX_HEAD + ''.join('\n' + v + '\n' for v in keep))

def build(only=()):
    fitz = _fitz(); new = collections.OrderedDict(); total = 0
    for pdf in sorted(glob.glob(os.path.join(LIB, 'pdf', '*.pdf'))):
        stem = os.path.basename(pdf)[:-4]; bid, cite = BOOKS.get(stem, (stem, stem))
        if only and bid not in only and stem not in only: continue
        doc = fitz.open(pdf); units = units_for(doc)
        d = os.path.join(LIB, 'md', bid); os.makedirs(d, exist_ok=True)
        for f in glob.glob(os.path.join(d, '*.md')): os.remove(f)
        pages = [doc[i].get_text() for i in range(len(doc))]
        rows = [f'# {bid}: {cite}\n\n| file | pdf pages | ~tokens | section | sub-headings |\n|---|---|---:|---|---|']
        cat = [f'## {bid} — {cite}\n`index/{bid}.md` · {len(doc)} pages · {len(units)} section files\n']
        for n, u in enumerate(units):
            fn = f'{n:03d}_{slug(u["path"].split(" > ")[-1])}.md'
            body = ''.join(f'\n<!-- p.{p} -->\n{pages[p - 1]}' for p in range(u['start'], u['end'] + 1))
            tok = len(body) // 4; total += tok
            with open(os.path.join(d, fn), 'w', encoding='utf-8') as fh:
                fh.write(f'# {u["path"]}\n\nSource: {cite}. PDF pages {u["start"]}-{u["end"]}. Cite as [{bid}/{fn} p.N].\n{body}')
            subs = '; '.join(u['subs'])[:400].replace('|', '/')
            rows.append(f'| {bid}/{fn} | {u["start"]}-{u["end"]} | {tok} | {u["path"].replace("|", "/")} | {subs} |')
            if u.get('top') or ' > ' not in u['path']: cat.append(f'- {u["path"]} (from `{bid}/{fn}`, p.{u["start"]})')
        os.makedirs(os.path.join(LIB, 'index'), exist_ok=True)
        open(os.path.join(LIB, 'index', f'{bid}.md'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
        new[bid] = '\n'.join(cat)
        print(f'{bid:12} {len(doc):5} pages -> {len(units):4} section files')
    write_index(new); os.makedirs(os.path.join(LIB, 'cards'), exist_ok=True)
    print(f'total ~{total:,} tokens of text in the section files built now; INDEX.md written'); routes()

# ---- official documentation published as web pages: one section file per page, a page marker at every h2 heading
def html_to_text(raw):
    from html.parser import HTMLParser
    SKIP = {'script', 'style', 'nav', 'footer', 'header', 'aside', 'form', 'button', 'svg', 'noscript', 'head'}
    BAD = re.compile(r'sidebar|toctree|headerlink|navbar|breadcrumb|prev-next|related|bd-toc|skip-link|dropdown|footer|page-header|sourcelink|copybtn', re.I)
    BLOCK = {'p', 'div', 'li', 'tr', 'br', 'pre', 'dt', 'dd', 'table', 'ul', 'ol', 'section', 'blockquote', 'h1', 'h2', 'h3', 'h4', 'h5'}
    class P(HTMLParser):
        def __init__(s): super().__init__(convert_charrefs=True); s.out = []; s.skip = None; s.depth = 0
        def handle_starttag(s, tag, attrs):
            if s.skip:
                if tag == s.skip: s.depth += 1
                return
            a = dict(attrs)
            if tag in SKIP or BAD.search((a.get('class') or '') + ' ' + (a.get('id') or '') + ' ' + (a.get('role') or '')) and tag in ('div', 'ul', 'a', 'span', 'section', 'p'):
                if tag not in ('br',): s.skip = tag; s.depth = 1
                return
            if tag in ('h1', 'h2', 'h3', 'h4'): s.out.append('\n\n' + ('\f' if tag in ('h1', 'h2') else '') + '#' * int(tag[1]) + ' ')
            elif tag in BLOCK: s.out.append('\n')
            elif tag in ('td', 'th'): s.out.append(' | ')
        def handle_endtag(s, tag):
            if s.skip:
                if tag == s.skip:
                    s.depth -= 1
                    if s.depth == 0: s.skip = None
                return
            if tag in BLOCK: s.out.append('\n')
        def handle_data(s, d):
            if not s.skip: s.out.append(d)
    p = P(); p.feed(raw); t = ''.join(p.out).replace('\xa0', ' ').replace('¶', '')
    m = re.search(r'\f# ', t)                                   # start at the page's own first heading when there is one
    if m: t = t[m.start():]
    t = re.sub(r'[ \t]+\n', '\n', t); t = re.sub(r'\n{3,}', '\n\n', t)
    return [x.strip() for x in t.split('\f') if x.strip()]

def http_get(url, dest=None):
    import urllib.request
    rq = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*'})
    with urllib.request.urlopen(rq, timeout=120) as r:
        if dest is None: return r.read()
        with open(dest + '.part', 'wb') as fh:
            while True:
                b = r.read(1 << 20)
                if not b: break
                fh.write(b)
    os.replace(dest + '.part', dest)

def fetch_html(e):
    bid, cite = e['id'], e['cite']; d = os.path.join(LIB, 'md', bid); os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, '*.md')): os.remove(f)
    rows = [f'# {bid}: {cite}\n\n| file | pdf pages | ~tokens | section | sub-headings |\n|---|---|---:|---|---|']
    cat = [f'## {bid} — {cite}\n`index/{bid}.md` · web documentation, {len(e["pages"])} pages · licence: {e["license"]}\n']; n = 0
    for title, url in e['pages']:
        try: parts = html_to_text(http_get(url).decode('utf-8', 'ignore'))
        except Exception as x: print(f'  could not fetch {url}: {x}'); continue
        if not parts: print(f'  nothing readable at {url}'); continue
        fn = f'{n:03d}_{slug(title)}.md'; n += 1
        body = ''.join(f'\n<!-- p.{i} -->\n{t}\n' for i, t in enumerate(parts, 1)); tok = len(body) // 4
        subs = '; '.join(re.sub(r'^#+ ', '', t.split('\n')[0]) for t in parts[1:])[:400].replace('|', '/')
        with open(os.path.join(d, fn), 'w', encoding='utf-8') as fh:
            fh.write(f'# {title}\n\nSource: {cite}, {url} (fetched {__import__("datetime").date.today()}). Licence: {e["license"]}. '
                     f'"Pages" are the sections of the web page, numbered in order. Cite as [{bid}/{fn} p.N].\n{body}')
        rows.append(f'| {bid}/{fn} | 1-{len(parts)} | {tok} | {title.replace("|", "/")} | {subs} |'); cat.append(f'- {title} (from `{bid}/{fn}`, p.1)')
    if not n: print(f'{bid}: nothing fetched'); return None
    os.makedirs(os.path.join(LIB, 'index'), exist_ok=True)
    open(os.path.join(LIB, 'index', f'{bid}.md'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
    print(f'{bid:12} {n:5} web pages -> {n:4} section files'); return '\n'.join(cat)

def installed(bid): return bool(glob.glob(os.path.join(LIB, 'md', bid, '*.md')))

def fetch(ids):
    if not ids: sys.exit('usage: booklib.py fetch <ID> [...]   (ids: booklib.py catalog all)')
    os.makedirs(os.path.join(LIB, 'pdf'), exist_ok=True); pdfs = []; docs = collections.OrderedDict(); manual = []
    for i in ids:
        e = ENTRY.get(i) or next((b for b in CAT['books'] if b['id'].lower() == i.lower()), None)
        if not e: print(f'{i}: not in the catalog (booklib.py catalog all)'); continue
        if e.get('pages'):
            c = fetch_html(e)
            if c: docs[e['id']] = c
            continue
        dest = os.path.join(LIB, 'pdf', e['stem'] + '.pdf')
        if os.path.exists(dest): print(f'{e["id"]}: already in pdf/'); pdfs.append(e['id']); continue
        if not e.get('url'): manual.append(e); continue
        print(f'{e["id"]}: downloading from {e["url"]}  (licence: {e["license"]})')
        try:
            http_get(e['url'], dest)
            if open(dest, 'rb').read(5) != b'%PDF-': os.remove(dest); raise ValueError('the server did not return a PDF')
            pdfs.append(e['id'])
        except Exception as x:
            print(f'  failed: {x}'); manual.append(e)
            if os.path.exists(dest + '.part'): os.remove(dest + '.part')
    if docs: write_index(docs)
    if pdfs: build(tuple(pdfs))
    elif docs: routes()
    for e in manual:
        why = 'needs a library subscription' if e['tier'] == 'subscription' else 'has no direct download link (or the download failed)'
        print(f'\nBY HAND  {e["id"]}: {why}. Open {e["page"]} , download the PDF, save it as\n    {os.path.join(LIB, "pdf", e["stem"] + ".pdf")}\n  then run: booklib.py build {e["id"]}')
    return 1 if manual else 0

def catalog_cmd(args):
    f = (args[0] if args else '').lower(); st = CAT.get('starters', {})
    def line(b): return f'  {b["id"]:12} {"installed" if installed(b["id"]) else "-":9} {b["tier"]:12} {b["kind"]:5} {b["cite"][:86]}\n{"":15}licence: {b["license"]}' + (f' · {b["note"]}' if b.get('note') else '')
    if f in st:
        print(f'Starter books for "{st[f]["label"]}":')
        for i in st[f]['books']: print(line(ENTRY[i]))
        print(f'\nfetch them:  booklib.py fetch {" ".join(st[f]["books"])}'); return
    if f in ('', 'fields'):
        print('Fields (booklib.py catalog <field> shows the starter books; booklib.py catalog all shows everything):')
        for k, v in st.items(): print(f'  {k:9} {v["label"]:62} {" ".join(v["books"])}')
        print('Official language documentation (for the language-semantics cards):')
        for k, v in CAT.get('languages', {}).items(): print(f'  {k:9} {" ".join(v)}')
        print(f'\nInstalled here ({LIB}): ' + (' '.join(b['id'] for b in CAT['books'] if installed(b['id'])) or 'none')); return
    sel = [b for b in CAT['books'] if f == 'all' or f in b['fields'] or f == b['tier'] or f == b['kind']]
    if not sel: sys.exit(f'no field, tier or kind "{f}"')
    for t, h in (('open', 'OPEN LICENCE (stated on the source page)'), ('free', 'FREE OFFICIAL COPY, rights reserved (fetched to this machine for your own use; do not redistribute)'), ('subscription', 'NOT FREE (library subscription)')):
        rows = [b for b in sel if b['tier'] == t]
        if rows: print(f'\n{h}'); [print(line(b)) for b in rows]

def load_index():
    rows = []
    for f in sorted(glob.glob(os.path.join(LIB, 'index', '*.md'))):
        for l in open(f):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if len(c) == 5 and c[0].endswith('.md'): rows.append(dict(file=c[0], pages=c[1], tok=int(c[2]), title=c[3], subs=c[4]))
    return rows

def rank(terms, rows, text=True, n=12):
    pats = [re.compile(r'\b' + re.escape(norm(t)).replace(r'\ ', r'\s+')) for t in terms]
    res = []
    for r in rows:
        if r['title'] in ('Front matter',) or re.search(r'\b(index|bibliography|references|contents|preface)\b', r['title'].lower()): continue
        leaf = norm(r['title'].split(' > ')[-1]); full = norm(r['title']); subs = norm(r['subs'])
        s = sum(12 * bool(p.search(leaf)) + 4 * bool(p.search(full)) + 5 * bool(p.search(subs)) for p in pats)
        hits = 0
        if text:
            try: body = norm(open(os.path.join(LIB, 'md', r['file'])).read())
            except OSError: body = ''
            hits = sum(len(p.findall(body)) for p in pats)
            s += min(10.0, 1000.0 * hits / max(len(body), 4000) * 4)
        if s > 0: res.append((s, hits, r))
    res.sort(key=lambda x: -x[0]); return res[:n]

def find(args):
    n = 12
    if '-n' in args: i = args.index('-n'); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    for s, hits, r in rank(args, load_index(), n=n):
        print(f'{s:5.1f}  md/{r["file"]}  p.{r["pages"]}  ~{r["tok"]} tok  hits={hits}  | {r["title"]}')

ROUTES = {  # method -> search terms (titles are matched first)
 'Linear regression (OLS), assumptions, diagnostics': ['linear regression', 'least squares', 'regression diagnostics'],
 'Standard errors: robust, clustered, sandwich': ['sandwich', 'robust standard errors', 'cluster-robust', 'clustered standard errors', 'heteroskedasticity-consistent', 'covariance matrix estimation', 'robust estimation of the covariance'],
 'Heteroskedasticity and serial correlation (GLS, HAC)': ['heteroskedasticity', 'serial correlation', 'generalized least squares', 'hac'],
 'GMM and overidentification tests': ['generalized method of moments', 'gmm', 'overidentifying restrictions'],
 'Specification tests: Hausman, RESET, nonnested': ['specification tests', 'hausman', 'nonnested', 'durbin-wu-hausman'],
 'Limited dependent variables: tobit, selection, censoring': ['tobit', 'sample selectivity', 'censored', 'truncated'],
 'Unit roots and cointegration': ['unit root', 'cointegration'],
 'Simultaneous equations and systems (SUR)': ['simultaneous equations', 'seemingly unrelated', 'multivariate models'],
 'Hypothesis testing, p-values, power': ['hypothesis testing', 'p-values', 'power'],
 'Multiple testing: FWER, FDR, Bonferroni, Benjamini-Hochberg': ['multiple testing', 'false discovery rate', 'bonferroni', 'multiple comparisons'],
 'Confidence intervals and coverage': ['confidence intervals', 'confidence sets'],
 'Bootstrap and resampling': ['bootstrap', 'jackknife', 'resampling'],
 'Permutation and randomization tests': ['permutation test', 'randomization test', 'fisher randomization'],
 'Logistic regression and binary outcomes': ['logistic regression', 'binary outcomes'],
 'Generalized linear models, count models, Poisson, negative binomial': ['generalized linear models', 'poisson regression', 'count data', 'overdispersion'],
 'Ordinal and multinomial models': ['ordinal', 'multinomial', 'proportional odds'],
 'Survival and event-history analysis': ['survival analysis', 'cox proportional hazards', 'censoring'],
 'Multilevel / hierarchical / mixed models': ['hierarchical models', 'multilevel', 'random effects', 'mixed models'],
 'Panel data and fixed effects': ['fixed effects', 'panel data', 'longitudinal'],
 'Missing data and imputation': ['missing data', 'multiple imputation', 'imputation'],
 'Model selection, information criteria, overfitting': ['model selection', 'aic', 'bic', 'overfitting'],
 'Cross-validation and train/test separation (leakage)': ['cross-validation', 'validation set', 'test error'],
 'Regularization: ridge, lasso, elastic net': ['lasso', 'ridge regression', 'shrinkage', 'regularization'],
 'Variable selection and stepwise procedures': ['variable selection', 'stepwise', 'subset selection'],
 'Nonlinearity: splines, GAMs, transformations': ['splines', 'generalized additive models', 'transformations'],
 'Interactions and marginal effects': ['interactions', 'interaction'],
 'Collinearity': ['collinearity', 'multicollinearity'],
 'Outliers, influence, robustness': ['outliers', 'influential observations', 'robust regression'],
 'Trees, random forests, boosting': ['random forests', 'boosting', 'decision trees'],
 'Classification metrics, ROC, calibration, class imbalance': ['roc', 'calibration', 'classification', 'confusion matrix'],
 'Clustering, mixture models, k-means': ['cluster analysis', 'k-means', 'mixture models', 'clustering'],
 'Dimension reduction: PCA, factor analysis': ['principal components', 'factor analysis', 'dimensionality reduction'],
 'Topic models and text embeddings': ['latent dirichlet allocation', 'topic models', 'word embeddings'],
 'Neural networks and deep learning training/evaluation': ['neural networks', 'deep learning', 'stochastic gradient descent'],
 'Bayesian inference, priors, posterior checks': ['prior distributions', 'posterior predictive', 'model checking', 'bayesian inference'],
 'MCMC and convergence diagnostics': ['markov chain monte carlo', 'convergence', 'gibbs sampler', 'hamiltonian monte carlo'],
 'Maximum likelihood and asymptotics': ['maximum likelihood', 'likelihood ratio', 'asymptotic'],
 'Nonparametric tests and rank methods': ['rank tests', 'wilcoxon', 'nonparametric'],
 'Density estimation and smoothing': ['kernel density', 'density estimation', 'smoothing'],
 'Time series and autocorrelation': ['time series', 'autocorrelation', 'autoregressive'],
 'Causal inference: potential outcomes, identification, confounding': ['potential outcomes', 'confounding', 'exchangeability', 'causal effect'],
 'Randomized experiments and design-based inference': ['randomized experiments', 'completely randomized', 'stratified', 'rerandomization'],
 'Matching and propensity scores': ['propensity score', 'matching', 'inverse probability weighting'],
 'Doubly robust estimation, g-methods': ['doubly robust', 'g-estimation', 'standardization', 'g-formula'],
 'Instrumental variables': ['instrumental variable', 'two-stage least squares', 'instrumental'],
 'Difference-in-differences and event studies': ['difference-in-differences', 'parallel trends', 'difference in differences'],
 'Regression discontinuity': ['regression discontinuity'],
 'Mediation and post-treatment variables': ['mediation', 'post-treatment', 'principal stratification'],
 'Selection bias, collider bias, sample selection': ['selection bias', 'collider', 'truncation'],
 'Measurement error': ['measurement error', 'measurement bias', 'errors in variables'],
 'Sensitivity analysis for unmeasured confounding': ['sensitivity analysis', 'unmeasured confounding', 'e-value'],
 'Heterogeneous effects and subgroup analysis': ['effect modification', 'heterogeneous treatment effects', 'subgroup'],
 'Survey weights, sampling, post-stratification': ['poststratification', 'survey', 'sampling weights', 'sampling'],
 'Network description: density, degree, paths, components': ['degree', 'density', 'geodesic', 'connectivity', 'components'],
 'Centrality and power': ['centrality', 'betweenness', 'eigenvector', 'pagerank'],
 'Cohesive subgroups and community detection': ['community detection', 'cliques', 'graph partitioning', 'modularity', 'cohesive'],
 'Structural equivalence, blockmodels, roles and positions': ['blockmodel', 'structural equivalence', 'stochastic block', 'positions'],
 'Network models: ERGM, random graphs, small world, preferential attachment': ['exponential random graph', 'random graph models', 'small-world', 'preferential attachment'],
 'Network sampling and inference with dependent observations': ['network sampling', 'sampling and estimation in network graphs', 'network topology inference'],
 'Homophily, influence, diffusion, contagion': ['homophily', 'diffusion', 'cascading behavior', 'epidemics', 'social influence'],
 'Two-mode / bipartite / ego networks': ['two-mode', 'bipartite', 'ego networks', 'affiliation'],
 'Network regression, QAP, dyadic dependence': ['qap', 'dyadic', 'network regression', 'processes on network graphs'],
 'Link prediction and network embeddings': ['link prediction', 'graph embedding', 'graph neural networks'],
}

def routes():
    rows = load_index(); out = ['# Method routes\n\nMethod -> section files most likely to state the governing principles (ranked; paths relative to `$CERBERUS_BOOKS/md/`). '
        'Built from section titles and text by `booklib.py routes`. A method not listed here: `booklib.py find <terms>`. Check `cards/` first: a card replaces the reading.\n']
    for m, terms in ROUTES.items():
        hit = rank(terms, rows, text=False, n=40); per = collections.Counter(); keep = []
        for s, _, r in hit:
            b = r['file'].split('/')[0]
            if per[b] < 2 and s >= 9: keep.append(r); per[b] += 1
            if len(keep) == 7: break
        out.append(f'\n## {m}\nterms: {", ".join(terms)}')
        out += [f'- `{r["file"]}` p.{r["pages"]} ~{r["tok"]} tok — {r["title"]}' for r in keep] or ['- (no title match; use `booklib.py find`)']
    open(os.path.join(LIB, 'METHOD_ROUTES.md'), 'w').write('\n'.join(out) + '\n'); print(f'METHOD_ROUTES.md: {len(ROUTES)} methods')

CIT = re.compile(r'\[([\w.-]+/[\w.-]+\.md) p\.(\d+)\]\s*["“]([^"”]{12,})["”]')

def verify(files):
    """Check every [<book>/<file>.md p.N] "quote" against the page it cites. A book that is not installed here (a
    subscription book, or one the user did not fetch) cannot be checked against its page: the quotation is then accepted
    only if it stands word for word in a card of this library (cards were verified when they were written), and counted
    separately, so a reviewer cannot invent a quotation from a book nobody can open."""
    bad = n = via = 0; cardtxt = None
    for f in files:
        for m in CIT.finditer(open(f).read()):
            n += 1; path, page, quote = m.group(1), m.group(2), norm(m.group(3))
            if not os.path.isdir(os.path.join(LIB, 'md', path.split('/')[0])):
                if cardtxt is None: cardtxt = ' '.join(norm(open(c, errors='ignore').read()) for c in glob.glob(os.path.join(LIB, 'cards', '*.md')))
                if quote in cardtxt: via += 1
                else: print(f'FAIL {f}: book {path.split("/")[0]} is not installed and the quote is in no card: "{m.group(3)[:70]}"'); bad += 1
                continue
            try: txt = open(os.path.join(LIB, 'md', path)).read()
            except OSError: print(f'FAIL {f}: no file {path}'); bad += 1; continue
            parts = re.split(r'<!-- p\.(\d+) -->', txt); pg = {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}
            near = ' '.join(norm(pg.get(str(int(page) + d), '')) for d in (-1, 0, 1))
            if quote not in near:
                where = [k for k, v in pg.items() if quote in norm(v)]
                print(f'FAIL {f}: [{path} p.{page}] quote not on that page' + (f' (found on p.{where[0]})' if where else ' (not in the section)') + f': "{m.group(3)[:70]}"'); bad += 1
    print(f'CITATIONS {"FAIL" if bad else "PASS"}: {n - bad - via}/{n} quotes found on the cited page' + (f'; {via} from books not installed here, matched word for word in a card' if via else '') + ('' if n else ' (no citations found: format is [<book>/<file>.md p.N] "quote")'))
    sys.exit(1 if bad or not n else 0)

def add(args):
    """A document of the user's own: copy it into the library, split it into section files, index it."""
    if not args or not os.path.isfile(args[0]): sys.exit('usage: booklib.py add <file.pdf|.md|.txt> [ID] ["citation"]')
    src = os.path.abspath(args[0]); base, ext = os.path.splitext(os.path.basename(src)); ext = ext.lower()
    bid = re.sub(r'[^A-Za-z0-9]', '', args[1] if len(args) > 1 else base)[:16] or 'Doc'
    if re.fullmatch(r'(?i)con|prn|aux|nul|com\d|lpt\d', bid): bid += 'Doc'       # names Windows reserves for devices
    cite = args[2] if len(args) > 2 else f'{base} (document added by the user)'
    if bid in ENTRY: sys.exit(f'{bid} is the id of a catalog entry: choose another id')
    stem = 'user_' + slug(base, 60); reg = local_docs()
    if any(v[0] == bid and k != stem for k, v in reg.items()): sys.exit(f'the id {bid} is already used by another document of yours: choose another id')
    for sub in ('pdf', 'md', 'index', 'cards'): os.makedirs(os.path.join(LIB, sub), exist_ok=True)
    reg[stem] = [bid, cite]; json.dump(reg, open(LOCAL, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); BOOKS[stem] = (bid, cite)
    if ext == '.pdf':
        import shutil; shutil.copy2(src, os.path.join(LIB, 'pdf', stem + '.pdf')); build((bid,))
    elif ext in ('.md', '.markdown', '.txt', '.rst', '.tex'):
        text = open(src, encoding='utf-8', errors='ignore').read()
        parts = [x for x in re.split(r'\n(?=#{1,2} \S)', text) if x.strip()] if ext in ('.md', '.markdown') else []
        if len(parts) < 2:                                   # no headings: sections of about 1,500 words, cut at paragraph ends
            parts, cur, n = [], [], 0
            for para in re.split(r'\n\s*\n', text):
                cur.append(para); n += len(para.split())
                if n >= 1500: parts.append('\n\n'.join(cur)); cur, n = [], 0
            if cur: parts.append('\n\n'.join(cur))
        d = os.path.join(LIB, 'md', bid); os.makedirs(d, exist_ok=True)
        for f in glob.glob(os.path.join(d, '*.md')): os.remove(f)
        rows = [f'# {bid}: {cite}\n\n| file | pdf pages | ~tokens | section | sub-headings |\n|---|---|---:|---|---|']
        cat = [f'## {bid} — {cite}\n`index/{bid}.md` · text document, {len(parts)} section files\n']
        for n, t in enumerate(parts):
            first = t.strip().split('\n')[0]; title = re.sub(r'^#+ ', '', first)[:90] if first.startswith('#') else f'Part {n + 1}'
            fn = f'{n:03d}_{slug(title)}.md'
            with open(os.path.join(d, fn), 'w', encoding='utf-8') as fh:
                fh.write(f'# {title}\n\nSource: {cite}. The document has no pages: this section counts as page 1. Cite as [{bid}/{fn} p.1].\n\n<!-- p.1 -->\n{t.strip()}\n')
            subs = '; '.join(re.findall(r'^#{3,} (.+)', t, re.M))[:400].replace('|', '/')
            rows.append(f'| {bid}/{fn} | 1-1 | {len(t) // 4} | {title.replace("|", "/")} | {subs} |'); cat.append(f'- {title} (from `{bid}/{fn}`, p.1)')
        open(os.path.join(LIB, 'index', f'{bid}.md'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
        write_index({bid: '\n'.join(cat)}); routes(); print(f'{bid:12} text document -> {len(parts):4} section files')
    else: sys.exit(f'{ext or "this file type"} is not supported: give a PDF, Markdown or plain-text file (save Word and web pages as PDF first)')
    print(f'added as {bid}. Find sections: booklib.py find <terms>. It stays on this machine and is not part of the repository.')

def cards():
    for f in sorted(glob.glob(os.path.join(LIB, 'cards', '*.md'))):
        t = open(f).read(); print(f'{os.path.basename(f):40} principles={len(re.findall(r"^- P\d+", t, re.M)):3}  {t.splitlines()[0][:70] if t else ""}')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    {'build': lambda: build(tuple(a[1:])), 'routes': routes, 'cards': cards, 'catalog': lambda: catalog_cmd(a[1:]), 'fetch': lambda: sys.exit(fetch(a[1:])), 'add': lambda: add(a[1:])}.get(a[0], lambda: find(a[1:]) if a[0] == 'find' else verify(a[1:]) if a[0] == 'verify' else print(__doc__))()
