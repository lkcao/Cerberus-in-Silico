#!/usr/bin/env python3
"""Zero-token steps of the certification pipeline.

  intake <out> [--spec FILE] [--data DIR] <code file or dir> ...
      Copy the code to <out>/original (read-only) and <out>/work, detect language, find out how each language can
      be run here, list the data files the code names and whether they exist, run static checks. Writes INTAKE.md.
  diff <out> <k>         review/diff_r<k>.diff (original -> work) and, from round 2, diff_r<k>_since_prev.diff;
                         snapshots work/ as review/work_r<k>/.
  run <out> original|work <tag>      execute the code in a private copy with the data; capture printed and written output
  outdiff <out> <tagA> <tagB> <file.md> <title>   which output lines with numbers differ between two runs
  blind <out> <k>        work/ without the fixer's FIX comments, and its diff: what certifiers judge first
  cardmatch <out>        stage 1: recognise the methods in the code (method_signatures.json) and put their principle cards in review/METHOD_BRIEF.md
  cardmatch-test [file]  accuracy of that matching on labelled code (selftest/cardmatch_cases.json)
  selftest <out> <key.json>   score a run on a seeded example (recall on planted defects, false alarms, false certification)
  open <out> <files...>  count open findings (blocking + should-fix) in findings / certifier files. Prints the number.
  finish <out> <status>  certified/ (the corrected code), CHANGES.diff, CERTIFICATE.md, REPORT.docx (the short audit report: one bullet per change).
"""
import os, re, sys, glob, json, shutil, hashlib, subprocess, datetime

WIN = os.name == 'nt'
if WIN and not sys.flags.utf8_mode:
    # Windows reads and writes text files in a regional encoding unless told otherwise; the pipeline's files are UTF-8.
    # The switch is given to this process only, so the code under review still runs as it does for its author.
    sys.exit(subprocess.call([sys.executable, '-X', 'utf8'] + sys.argv))
if WIN:
    # One path form throughout (C:/Users/...): Windows accepts it, and so do bash and diff, which this script calls.
    # The functions of os.path that return a path are wrapped for this script alone; the library's own module is not
    # altered (its functions call one another and rely on the backslash).
    import ntpath
    class _Path:
        def __getattr__(self, n):
            f = getattr(ntpath, n)
            return (lambda *a, **k: f(*a, **k).replace('\\', '/')) if n in ('join', 'relpath', 'abspath', 'normpath', 'dirname', 'expanduser') else f
    class _OS:
        path = _Path()
        def __getattr__(self, n): return getattr(_os, n)
    _os = os; os = _OS()
    # Lines end with a line feed alone, in what is printed and in every file written, as on macOS and Linux: the driver
    # reads these values back in bash, where a carriage return would become part of the value ("PASS\r" is not "PASS").
    sys.stdout.reconfigure(newline='\n'); sys.stderr.reconfigure(newline='\n')
    import builtins
    def open(f, mode='r', *a, **k):
        if 'b' not in mode and any(c in mode for c in 'wax+') and len(a) < 4: k.setdefault('newline', '\n')
        return builtins.open(f, mode, *a, **k)

def _dec(b):
    """Output of a program as text: UTF-8 where it is UTF-8, else the regional encoding of the machine; never an error."""
    if b is None or isinstance(b, str): return b
    try: s = b.decode('utf-8')
    except UnicodeDecodeError: s = b.decode('mbcs' if WIN else 'latin-1', 'replace')
    return s.replace('\r\n', '\n')
_srun = subprocess.run
def _run(*a, **k):
    txt = k.pop('text', False); r = _srun(*a, **k)
    if txt: r.stdout, r.stderr = _dec(r.stdout), _dec(r.stderr)
    return r
subprocess.run = _run
BASHX = shutil.which('bash') or 'bash'       # by full path: on Windows the bare name can start the WSL launcher instead of Git Bash
DIFFX = [shutil.which('diff') or 'diff'] + (['--strip-trailing-cr'] if WIN else [])

def _starts(py):
    try: return bool(py) and _srun([py, '-c', 'import sys'], capture_output=True, timeout=30).returncode == 0
    except Exception: return False
def _userpy():
    """The user's Python: CERT_PYTHON, else the first Python on the PATH, else this interpreter. On Windows a name on the
    PATH is tried before it is trusted: "python3" can be a shortcut to the Microsoft Store."""
    c = os.environ.get('CERT_PYTHON', '').replace('\\', '/')
    if WIN and re.match(r'/[A-Za-z]/', c): c = c[1] + ':' + c[2:]     # the Git Bash form /c/Users/... of a Windows path
    if c: return c
    for n in ('python3', 'python'):
        w = shutil.which(n)
        if w and (not WIN or _starts(w)): return w.replace('\\', '/')
    return sys.executable.replace('\\', '/')
# The pipeline's own scripts may run in their own environment (setup.sh makes one); the code under review runs with
# the user's Python. It is looked for when first needed.
_UPY = []
def userpy():
    if not _UPY: _UPY.append(_userpy())
    return _UPY[0]

def set_writable(d, on):
    """chmod -R u+w / a-w without the chmod program (links are left alone, as chmod -R leaves them)."""
    for a, _, fs in os.walk(d):
        for x in [a] + [os.path.join(a, y) for y in fs]:
            if os.path.islink(x): continue
            try: m = os.stat(x).st_mode; os.chmod(x, (m | 0o200) if on else (m & ~0o222))
            except OSError: pass

def stata_do(stata, f):
    """Batch run of a do-file: -b on macOS and Linux; /e on Windows (/b there ends with a dialog that waits for a click)."""
    return f'{stata} {"/e" if WIN else "-b"} do {f}'

def is_lite(out):
    """The mode of a run is fixed when the run folder is created (review/MODE.txt, written by the driver)."""
    try: return open(os.path.join(out, 'review', 'MODE.txt')).read().strip() == 'lite'
    except OSError: return os.environ.get('CERBERUS_MODE') == 'lite'

LANG = {'.py': 'Python', '.ipynb': 'Python notebook', '.r': 'R', '.rmd': 'R Markdown', '.qmd': 'Quarto', '.do': 'Stata', '.ado': 'Stata',
        '.sps': 'SPSS', '.sas': 'SAS', '.jl': 'Julia', '.sql': 'SQL', '.m': 'MATLAB/Octave'}
DATA = re.compile(r'''["'`]([^"'`\n]{2,200}\.(?:csv|tsv|dta|sav|por|zsav|parquet|rds|rdata|rda|xlsx|xls|json|jsonl|feather|pkl|pickle|txt|sas7bdat|dat|npy|npz|h5|hdf5|db|sqlite|duckdb|gz|zip))["'`]''', re.I)
STATA_USE = re.compile(r'^\s*(?:use|import\s+\w+|insheet|merge\s+[1m]:[1m]\s+.*?using|append\s+using|joinby\s+.*?using)\s+(?:using\s+)?"?([^\s",]+)', re.I | re.M)

def bash(cmd, t, merge=False):
    """Run a command line in bash (a login shell, so that `module load` works on clusters). When the time limit passes,
    the whole process tree is ended, not only the shell, and subprocess.TimeoutExpired is raised."""
    pr = subprocess.Popen([BASHX, '-lc', cmd], stdout=subprocess.PIPE, stderr=subprocess.STDOUT if merge else subprocess.PIPE, start_new_session=True)
    try: so, se = pr.communicate(timeout=t)
    except subprocess.TimeoutExpired:
        try:
            if WIN: _srun(['taskkill', '/F', '/T', '/PID', str(pr.pid)], capture_output=True)
            else: import signal; os.killpg(pr.pid, signal.SIGKILL)
        except OSError: pass
        try: pr.communicate(timeout=15)                 # ended processes release their files and folders a moment later
        except Exception: pass
        raise
    return subprocess.CompletedProcess(cmd, pr.returncode, _dec(so), _dec(se) or '')

def sh(cmd, t=60):
    try: return bash(cmd, t)
    except Exception as e: return subprocess.CompletedProcess(cmd, 1, '', str(e))

def sha(f): return hashlib.sha256(open(f, 'rb').read()).hexdigest()

def fresh_copy(src, dst):
    """Copy a tree to dst, replacing dst, and leave the copy writable (work/ is read-only while it is certified)."""
    if os.path.isdir(dst): set_writable(dst, True); shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store')); set_writable(dst, True)

JUNK = ('__pycache__', '.DS_Store', '.Rhistory', '.ipynb_checkpoints')   # left by interpreters and the system: never part of the code under review
def files_under(d): return sorted(os.path.relpath(os.path.join(a, x), d) for a, _, fs in os.walk(d) for x in fs
                                 if not x.endswith('.pyc') and x not in JUNK and not any(s in JUNK for s in os.path.relpath(a, d).replace(os.sep, '/').split('/')))

PAPER_NAME = re.compile(r'^(spec|paper|manuscript|draft|article|methods?|prereg|pre-?analysis|pap|readme)', re.I)
def doc_text(p):
    """Text of a paper or description (PDF, Word, TeX, Markdown, plain text); None when it cannot be read here."""
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf':
            try: import pymupdf as fitz
            except ImportError: import fitz
            return '\n'.join(pg.get_text() for pg in fitz.open(p))
        if ext == '.docx':
            from docx import Document
            return '\n'.join(x.text for x in Document(p).paragraphs)
        return open(p, errors='ignore').read()
    except Exception: return None

def find_paper(srcdir):
    """The author's description of the analysis, if one lies next to the code: a file named like a paper or spec,
    else the only PDF / Word / TeX file in the folder that holds real text (a figure saved as PDF does not)."""
    try: fs = sorted(f for f in os.listdir(srcdir) if os.path.isfile(os.path.join(srcdir, f)) and not f.startswith('.'))
    except OSError: return None
    docs = [f for f in fs if os.path.splitext(f)[1].lower() in ('.pdf', '.docx', '.tex', '.md', '.txt')]
    named = [f for f in docs if PAPER_NAME.match(f)]
    named.sort(key=lambda f: (not f.lower().startswith('spec'), f.lower().startswith('readme'), f))
    rest = [f for f in docs if f not in named and os.path.splitext(f)[1].lower() in ('.pdf', '.docx', '.tex')]
    for f in named + (rest if len(rest) == 1 else []):
        t = doc_text(os.path.join(srcdir, f))
        if t and len(t.strip()) >= 1500 or (t and t.strip() and f.lower().startswith('spec')): return f, t
    return None

SPEC_MAX = 60000   # characters (about 15k tokens): every reviewer reads the spec
def write_spec(out, name, text, how):
    text = re.sub(r'\n{3,}', '\n\n', text.strip()); cut = len(text) > SPEC_MAX
    open(os.path.join(out, 'SPEC.md'), 'w').write(f'# What the code is for (the author\'s own description)\n\nFrom `{name}` ({how}).'
        + (f' Only the first {SPEC_MAX:,} of {len(text):,} characters are given here.' if cut else '') + '\n\n' + text[:SPEC_MAX] + '\n')
    return f'`{name}` ({how}' + (', shortened' if cut else '') + ')'

def intake(out, spec, data, srcs):
    orig, work = os.path.join(out, 'original'), os.path.join(out, 'work')
    os.makedirs(os.path.join(out, 'review'), exist_ok=True)
    if os.path.isdir(orig):
        print('intake: original/ exists, keeping it')
        if not os.path.isdir(work): shutil.copytree(orig, work); set_writable(work, True)
    else:
        os.makedirs(orig)
        for s in srcs:
            s = os.path.abspath(s)
            if os.path.isdir(s):
                for rel in files_under(s):
                    if os.path.splitext(rel)[1].lower() in LANG and '/.' not in '/' + rel:
                        os.makedirs(os.path.dirname(os.path.join(orig, rel)), exist_ok=True); shutil.copy2(os.path.join(s, rel), os.path.join(orig, rel))
            else: shutil.copy2(s, os.path.join(orig, os.path.basename(s)))
        shutil.copytree(orig, work); set_writable(orig, False)
    src0 = os.path.abspath(srcs[0]); srcdir = src0 if os.path.isdir(src0) else os.path.dirname(src0)
    goal = 'none given, and no paper or description was found next to the code: the goal is read from the code'
    if os.path.exists(os.path.join(out, 'SPEC.md')): goal = 'see the description below (kept from the first start of this run)'
    elif spec:
        t = doc_text(spec)
        goal = write_spec(out, os.path.basename(spec), t, 'given with -s') if t and t.strip() else f'`{os.path.basename(spec)}` was given with -s but could not be read as text here (PDF needs PyMuPDF, Word needs python-docx: setup.sh deps)'
    else:
        hit = find_paper(srcdir)
        if hit: goal = write_spec(out, hit[0], hit[1], 'found next to the code; -s chooses another file')
    fl = files_under(orig); langs = sorted({LANG.get(os.path.splitext(f)[1].lower(), '?') for f in fl})
    run = {'Python': f'"{userpy()}" <file>   (available)', 'Python notebook': f'"{userpy()}" -m jupyter nbconvert --to notebook --execute <file>   (if jupyter is installed)'}
    r = sh('(command -v Rscript || (module load r >/dev/null 2>&1 && command -v Rscript))')
    rs = r.stdout.strip().splitlines()[-1] if r.returncode == 0 and r.stdout.strip() else ''
    rcmd = ('Rscript' if sh('command -v Rscript').returncode == 0 else 'module load r && Rscript') if rs else ''
    if WIN and not rs:                                  # Windows: R is usually installed without being put on the PATH
        w = sorted(glob.glob('C:/Program Files/R/R-*/bin/Rscript.exe'))
        if w: rs = w[-1]; rcmd = f'"{rs}"'
    for k in ('R', 'R Markdown', 'Quarto'): run[k] = f"bash -lc '{rcmd} <file>'   (available)" if rs else 'NOT AVAILABLE on this machine: reason from the code, say "not executed"'
    r = sh('for b in stata-mp stata-se stata; do command -v $b && exit 0; done; module load stata >/dev/null 2>&1 && for b in stata-mp stata-se stata; do command -v $b && exit 0; done; exit 1')
    st = os.path.basename(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 and r.stdout.strip() else ''
    if not st:                                          # macOS: the console binary sits inside the application bundle
        mac = sorted(glob.glob('/Applications/Stata*/Stata*.app/Contents/MacOS/stata-*') + glob.glob('/Applications/Stata*.app/Contents/MacOS/stata-*'))
        if mac: st = f'"{mac[0]}"'
    pre = '' if st and sh(f'command -v {st}').returncode == 0 else 'module load stata && '
    if WIN and not st:                                  # Windows: the program sits in Program Files; MP, then SE, then BE
        w = [x for k in ('MP', 'SE', 'BE', '') for x in sorted(glob.glob(f'C:/Program Files*/Stata*/Stata{k}-64.exe'))]
        if w: st = f'MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL="*" "{w[0]}"'; pre = ''
    scmd = stata_do(pre + st, '<file>')
    run['Stata'] = f"bash -lc '{scmd}'   (available; batch mode writes <file>.log in the current directory)" if st else 'NOT AVAILABLE on this machine: reason from the code, say "not executed"'
    r = sh('command -v pspp'); run['SPSS'] = 'pspp <file>   (PSPP, an SPSS-compatible subset: differences from SPSS are possible, say so)' if r.returncode == 0 else 'NOT AVAILABLE on this machine (no SPSS or PSPP): reason from the code, say "not executed"'
    L = [f'# Intake ({datetime.date.today()})\n', f'Submitted from: `{srcdir}`' + (f' · data folder given: `{data}`' if data else ''), f'Languages: {", ".join(langs)}', f'Stated goal: {goal}\n', '## Files\n| file | language | lines | sha256 (first 12) |\n|---|---|---:|---|']
    refs = {}; static = []
    for f in fl:
        p = os.path.join(orig, f); src = open(p, errors='ignore').read(); ext = os.path.splitext(f)[1].lower()
        L.append(f'| original/{f} | {LANG.get(ext, "?")} | {src.count(chr(10)) + 1} | {sha(p)[:12]} |')
        for d in set(DATA.findall(src)) | (set(STATA_USE.findall(src)) if ext in ('.do', '.ado') else set()):
            if re.search(r'[$`{}*]|^https?:', d): refs[d] = 'path built at run time or remote: not checked'; continue
            cands = [d] if os.path.isabs(d) else [os.path.join(b, d) for b in ([data] if data else []) + [srcdir, os.path.dirname(os.path.join(srcdir, f))]]
            if ext in ('.do', '.ado') and not os.path.splitext(d)[1]: cands += [c + '.dta' for c in cands]
            hit = next((c for c in cands if os.path.exists(c)), None)
            refs[d] = f'exists: `{hit}`' if hit else 'NOT FOUND (output of the code, or missing input)'
        if ext == '.py':
            try: compile(src, f, 'exec')            # in memory: nothing is written next to read-only code
            except SyntaxError as e: static.append(f'{f}: does not compile: line {e.lineno}: {e.msg}')
            r = subprocess.run([sys.executable, '-m', 'pyflakes', p], capture_output=True, text=True)
            static += [x.replace(orig + '/', '') for x in (r.stdout or '').splitlines() if 'undefined name' in x or 'redefinition' in x or 'syntax' in x.lower()]
        if ext == '.r' and rs:
            r = sh(f'{rcmd} -e \'invisible(parse("{p}"))\'')
            if r.returncode: static.append(f'{f}: R parse error: {(r.stderr.strip().splitlines() or [""])[-1][:200]}')
    L += ['\n## How to run each language here'] + [f'- **{k}**: `{run.get(k, "NOT AVAILABLE on this machine: reason from the code")}`' for k in langs]
    L.append(f'\nRun from a copy inside your scratch folder with the working directory the code expects (it was written to run from `{srcdir}`); never write into that folder: redirect outputs to your scratch folder.')
    L += ['\n## Data files named in the code'] + ([f'- `{k}` — {v}' for k, v in sorted(refs.items())] or ['- none found by pattern (the code may build paths at run time)'])
    L += ['\n## Static checks'] + ([f'- {x}' for x in static] or ['- nothing reported (Python: compile + undefined names; R: parse; Stata/SPSS: no static checker)'])
    nl = sum(open(os.path.join(orig, f), errors='ignore').read().count('\n') + 1 for f in fl)
    if nl > 1500: L.append(f'\n## Size\n{nl} lines in {len(fl)} files. Detection falls as the amount under review grows: auditors review file by file, in the order of the data flow, then one pass across steps.')
    json.dump({'srcdir': srcdir, 'data': data, 'files': fl, 'sha': {f: sha(os.path.join(orig, f)) for f in fl}, 'rcmd': rcmd, 'stata': (pre + st) if st else '', 'lines': nl}, open(os.path.join(out, 'review', 'intake.json'), 'w'))
    open(os.path.join(out, 'INTAKE.md'), 'w').write('\n'.join(L) + '\n'); print(f'intake: {len(fl)} files ({", ".join(langs)}), {len(refs)} data references, {len(static)} static problems -> {out}/INTAKE.md')
    return 0 if fl else 1

TEXT_OUT = ('.log', '.txt', '.csv', '.tsv', '.tex', '.md', '.json', '.out', '.lst', '.html')
# run-to-run noise is masked inside the line (the line is kept, so a changed number next to a date is still seen)
NOISE = re.compile(r'\b\d{1,2}:\d{2}(:\d{2})?(\.\d+)?\b|\b\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{4}\b|\b[\d.]+ ?(seconds|secs?|ms)\b|\bt=[\d.]+|(/[\w.\-]+){3,}|[A-Za-z]:[\\/][^\s"\x27]+|0x[0-9a-f]{6,}|\bSt\d{3,}\.\d{6}\b|\bST_[0-9a-f]+\.tmp\b', re.I)   # last two: Stata temporary file names

def run(out, which, tag):
    """Execute original/ or work/ in a private copy with the data, capture what it prints and writes. No tokens."""
    info = json.load(open(os.path.join(out, 'review', 'intake.json'))); rd = os.path.join(out, 'review', 'runs', tag)
    note = os.path.join(out, 'review', 'runs', tag + '.status')
    def stop(msg):
        os.makedirs(os.path.dirname(note), exist_ok=True); open(note, 'w').write('not executed: ' + msg + '\n'); print('not executed: ' + msg)
        if os.path.isdir(rd): set_writable(rd, True); shutil.rmtree(rd, ignore_errors=True)          # never leave an older run to be compared by mistake
        return 1
    if os.environ.get('CERT_NO_RUN') == '1': return stop('CERT_NO_RUN=1')
    code = info['files']; entry = os.environ.get('CERT_ENTRY')
    if not entry:
        if len(code) == 1: entry = code[0]
        else:
            m = [f for f in code if re.match(r'(00_?|0_?)?(main|master|run_all|run|make|analysis)\.', os.path.basename(f), re.I)]
            if len(m) == 1: entry = m[0]
            else: return stop(f'{len(code)} code files and no single entry point found (set CERT_ENTRY=<file relative to the code folder>)')
    ext = os.path.splitext(entry)[1].lower()
    if ext == '.py': cmd = f'"{userpy()}" "{entry}"'
    elif ext == '.r' and info['rcmd']: cmd = f'{info["rcmd"]} "{entry}"'
    elif ext == '.do' and info['stata']: cmd = stata_do(info['stata'], f'"{entry}"')
    else: return stop(f'no way to run {LANG.get(ext, ext)} on this machine')
    lim = float(os.environ.get('CERT_COPY_LIMIT_GB', '2')) * 1e9; srcs = [d for d in dict.fromkeys([info['srcdir'], info['data']]) if d]; total = 0; todo = []
    for d in srcs:
        for a, dn, fs in os.walk(d):
            dn[:] = [x for x in dn if os.path.normcase(os.path.abspath(os.path.join(a, x))) != os.path.normcase(os.path.abspath(out)) and not x.startswith('.') and not x.endswith('_certified')]
            for x in fs:
                f = os.path.join(a, x)
                if os.path.splitext(x)[1].lower() in LANG or os.path.islink(f): continue
                total += os.path.getsize(f); todo.append((f, os.path.relpath(f, d)))
    if total > lim: return stop(f'input data are {total / 1e9:.1f} GB, above the copy limit ({lim / 1e9:.0f} GB; CERT_COPY_LIMIT_GB): the driver does not run code against data it cannot copy')
    fresh_copy(os.path.join(out, which), rd)
    for f, rel in todo:
        t = os.path.join(rd, rel)
        if not os.path.exists(t): os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copy2(f, t)
    before = {f: os.path.getmtime(os.path.join(rd, f)) for f in files_under(rd)}; t0 = datetime.datetime.now()
    try: r = bash(f'cd "{os.path.join(rd, os.path.dirname(entry))}" && {cmd.replace(entry, os.path.basename(entry))}', int(os.environ.get('CERT_RUN_TIMEOUT', '900')), merge=True); so, rc = r.stdout, r.returncode
    except subprocess.TimeoutExpired:
        return stop(f'run exceeded {os.environ.get("CERT_RUN_TIMEOUT", "900")} s (CERT_RUN_TIMEOUT)')
    open(os.path.join(rd, '_stdout.txt'), 'w').write(so)
    outs = ['_stdout.txt'] + [f for f in files_under(rd) if f != '_stdout.txt' and os.path.splitext(f)[1].lower() in TEXT_OUT and (f not in before or os.path.getmtime(os.path.join(rd, f)) > before[f] + 1e-6) and os.path.getsize(os.path.join(rd, f)) < 5e6]
    if ext == '.do' and re.search(r'^r\(\d+\);', '\n'.join(open(os.path.join(rd, f), errors='ignore').read() for f in outs), re.M): rc = rc or 1
    other = {f: [os.path.getsize(os.path.join(rd, f)), sha(os.path.join(rd, f))[:16]] for f in files_under(rd) if f not in outs and f != '_run.json' and (f not in before or os.path.getmtime(os.path.join(rd, f)) > before[f] + 1e-6)}
    json.dump({'entry': entry, 'rc': rc, 'seconds': (datetime.datetime.now() - t0).seconds, 'outputs': outs, 'other': other}, open(os.path.join(rd, '_run.json'), 'w'))
    word = 'executed' if rc == 0 else 'RUN FAILED'
    open(note, 'w').write(f'{word}: exit code {rc}, {len(outs)} text outputs, {len(other)} other files written, {(datetime.datetime.now() - t0).seconds} s\n'); print(f'{word} {which}/{entry}: exit code {rc}, {len(outs)} text outputs')
    return 0 if rc == 0 else 3

def _lines(rd, f):
    try: return [re.sub(r'\s+', ' ', NOISE.sub('~', l)).strip() for l in open(os.path.join(rd, f), errors='ignore').read().splitlines() if l.strip()]
    except OSError: return None

def outdiff(out, a, b, dest, title):
    """Mechanical comparison of what two runs printed and wrote: which lines with numbers changed."""
    import difflib
    ra, rb = (os.path.join(out, 'review', 'runs', x) for x in (a, b)); L = [f'# {title}\n']
    for x in (a, b):
        s = os.path.join(out, 'review', 'runs', x + '.status'); L.append(f'- `{x}`: {open(s).read().strip() if os.path.exists(s) else "no run"}')
    try: ja, jb = json.load(open(os.path.join(ra, '_run.json'))), json.load(open(os.path.join(rb, '_run.json')))
    except OSError: L.append('\n**NO COMPARISON: at least one of the two runs was not executed.** Nothing here supports or contradicts any claim about outputs.'); open(os.path.join(out, 'review', dest), 'w').write('\n'.join(L) + '\n'); print('no comparison'); return
    if ja['rc'] or jb['rc']: L.append(f'\n**A RUN FAILED (exit codes {ja["rc"]} and {jb["rc"]}).** The comparison below is of what was printed before the failure and proves nothing about results.')
    tot = 0; body = []; full = []
    for f in sorted(set(ja['outputs']) | set(jb['outputs'])):
        la, lb = _lines(ra, f), _lines(rb, f)
        if la is None or lb is None: body.append(f'\n## {f}\nonly in `{a if lb is None else b}`'); tot += 1; continue
        d = [x for x in difflib.unified_diff(la, lb, a, b, lineterm='', n=1) if not x.startswith(('---', '+++'))]
        ch = [x for x in d if x[:1] in '+-']; num = [x for x in ch if re.search(r'\d', x)]
        if ch: tot += len(num); full += [f'##### {f}'] + d; body.append(f'\n## {f}\n{len(num)} changed lines containing numbers ({len(ch)} changed lines in all)\n```\n' + '\n'.join(x[:300] for x in d[:160]) + (f'\n... ({len(d) - 160} more lines: see {dest[:-3]}.full.diff)' if len(d) > 160 else '') + '\n```')
    oa, ob = ja.get('other', {}), jb.get('other', {}); oth = [f'| {f} | {oa.get(f, ["-", "-"])[0]} | {ob.get(f, ["-", "-"])[0]} | {"same" if oa.get(f) == ob.get(f) else "DIFFERENT"} |' for f in sorted(set(oa) | set(ob))]
    if oth: body.append('\n## Other files written (binary or large: compared by size and hash only)\n| file | bytes in ' + a + ' | bytes in ' + b + ' | content |\n|---|---:|---:|---|\n' + '\n'.join(oth)); tot += sum('DIFFERENT' in x for x in oth)
    open(os.path.join(out, 'review', dest[:-3] + '.full.diff'), 'w').write('\n'.join(full) + '\n')
    L.append((f'\n**{tot} changed output lines containing numbers or changed files** (dates, times and paths masked). `-` = {a}, `+` = {b}.' if body else '\n**Outputs are identical** (dates, times and paths masked).') + ' Covered: what the program printed, text files it wrote under 5 MB (line by line), and other files it wrote (by hash). Not covered: files written outside its folder, and anything the program did not write.')
    open(os.path.join(out, 'review', dest), 'w').write('\n'.join(L + body) + '\n'); print(tot)

def blind(out, k):
    """work/ with the fixer's FIX comments removed, and its diff against the original: what a certifier judges first."""
    bd = os.path.join(out, 'review', f'blind_r{k}')
    fresh_copy(os.path.join(out, 'work'), bd); n = 0
    for f in files_under(bd):
        if os.path.splitext(f)[1].lower() not in LANG: continue
        src = open(os.path.join(bd, f), encoding='latin-1', newline='').read().split('\n'); keep = []   # latin-1: every byte kept, whatever the file's encoding
        for l in src:
            if (re.match(r'^\s*(#|\*|//|--|%)\s*FIX\b', l) and not re.search(r'\*/\s*$', l)) or re.match(r'^\s*/\*\s*FIX\b.*\*/\s*$', l): n += 1; keep.append(''); continue   # whole-line FIX comments only, replaced by an empty line so that line numbers stay those of work/; code lines are never altered
            keep.append(l)
        open(os.path.join(bd, f), 'w', encoding='latin-1', newline='').write('\n'.join(keep))
    r = subprocess.run(DIFFX + ['-ruN', '-x', '__pycache__', '-x', '.DS_Store', 'original', f'review/blind_r{k}'], cwd=out, capture_output=True, text=True); open(os.path.join(out, 'review', f'blind_r{k}.diff'), 'w').write(r.stdout)
    # the ledger's decisions without its explanations: what was decided, not why
    rows = ['| ID(s) | class | decision | file:lines changed |', '|---|---|---|---|']
    try:
        for l in open(os.path.join(out, 'review', 'LEDGER.md'), errors='ignore'):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if len(c) >= 4 and re.search(r'\b[SXC]\d', c[0]) and not set(c[0]) <= set('-: '): rows.append('| ' + ' | '.join(c[:4]) + ' |')
    except OSError: pass
    open(os.path.join(out, 'review', f'LEDGER_STATUS_r{k}.md'), 'w').write('# Ledger decisions, explanations withheld\n\n' + '\n'.join(rows) + '\n'); print(n)

def last_verdict(f):
    """PASS or FAIL only if the last line that starts with 'Verdict:' is exactly that; anything else is INVALID."""
    try: v = [x.strip() for x in open(f, errors='ignore').read().splitlines() if x.strip().startswith('Verdict:')]
    except OSError: return 'MISSING'
    if not v: return 'MISSING'
    return v[-1].split(':', 1)[1].strip() if v[-1] in ('Verdict: PASS', 'Verdict: FAIL') else 'INVALID'

def gate(f, kind):
    """Is this reviewer output complete and consistent? Prints OK or the list of what is missing; exit 1 if not OK.
    kind: methods | auditor | certifier. A PASS that fails the gate does not count."""
    try: t = open(f, errors='ignore').read()
    except OSError: print('MISSING file'); return 1
    bad = []; v = last_verdict(f)
    if v not in ('PASS', 'FAIL'): bad.append("last 'Verdict:' line must be exactly 'Verdict: PASS' or 'Verdict: FAIL'")
    blocks = re.split(r'^### ', t, flags=re.M)[1:]
    openf = [b.split('\n')[0][:60] for b in blocks if re.search(r'\[(blocking|should-fix)\]', b.split('\n')[0]) and not re.search(r'\b(void|withdrawn)\b', b, re.I)]
    if v == 'PASS' and openf: bad.append(f'PASS with {len(openf)} blocking/should-fix finding(s) of your own: either they stand (then FAIL) or mark them withdrawn')
    for b in blocks:
        h = b.split('\n')[0]
        if re.search(r'\[(blocking|should-fix)\]', h) and not re.search(r'^\**Evidence:?\**:?\s*\S', b, re.M): bad.append(f'finding "{h[:40]}" has no Evidence line: give evidence or make it a note')
    if kind == 'certifier':
        for b in blocks:
            h = b.split('\n')[0]
            if '[blocking]' in h and not re.search(r'^\**Material:?\**:?\s*\S', b, re.M): bad.append(f'blocking finding "{h[:40]}" has no Material line: name the criterion it meets (sign / significance / size / meaning / does not run or is not reproducible) with the old and new value, or relabel it should-fix')
    if kind in ('auditor', 'certifier'):
        for key in ('Coverage', 'Executed', 'Unverified'):
            if not re.search(r'^[#*\s]*' + key + r'\b', t, re.M): bad.append(f"no '{key}:' section")
    if kind == 'auditor':
        m = re.search(r'^[#*\s]*Checks\b(.*?)(?=^[#*\s]*(Coverage|Executed|Unverified|Verdict)\b)', t, re.M | re.S)
        nums = set(int(x) for x in re.findall(r'^\s*[|\-*]?\s*(\d{1,2})\s*[|.):]', m.group(1), re.M)) if m else set()
        miss = sorted(set(range(1, 17)) - nums)
        if miss: bad.append(f'Checks table: no answer for item(s) {miss} of CHECKS.md (each needs n.a. / ok (file:line, how) / a finding ID)')
    print('OK' if not bad else 'INCOMPLETE: ' + '; '.join(bad)); return 1 if bad else 0

NOEFFECT = re.compile(r'^\W*(none|n\.?a\.?|no (change|effect|impact|difference)\b|does not (change|affect)|unchanged|readab|maintain|style|stylistic|clarity|cosmetic|convention|best practice|good practice|efficien|speed|robustness of the code|future|portab|consistency of (the )?code)', re.I)

def triage(f, kind='auditor', out=None):
    """No tokens: the materiality threshold, applied to a reviewer's output file (the rule is in prompts/COMMON.md).
    - a finding that names no output it changes is about how the code is written: set aside as a note;
    - `blocking` needs a `Material:` line naming which criterion is met (sign, significance, size, meaning, does not run);
      without one it counts as `should-fix` (changes an output, below the threshold or size not shown);
    - auditors' should-fix findings still go to the fixer once (round 1 costs one session whatever it holds);
    - in certification only material findings can fail the code: a certifier's should-fix, and a `not closed` on a ledger row
      whose findings are all below the threshold, are listed for the author and do not start another round.
    Headers are rewritten in place with the reason, so nothing is hidden; the certificate lists everything set aside."""
    try: t = open(f, errors='ignore').read()
    except OSError: return 0
    parts = re.split(r'(?m)^(?=### )', t); n = 0
    for i, b in enumerate(parts):
        h = b.split('\n')[0]; m = re.match(r'### (\S+) \[(blocking|should-fix)\](.*)', h)
        if not m or re.search(r'\b(void|withdrawn)\b', b, re.I): continue
        imp = re.search(r'^\**Impact:?\**:?\s*(.*)', b, re.M); has_check = re.search(r'^\**Check:?\**:?\s*checks/', b, re.M)
        mat = re.search(r'^\**Material:?\**:?\s*(sign|significance|size|meaning|does not run|not reproducible)', b, re.M | re.I); new = None
        if not re.search(r'^\**Evidence:?\**:?\s*\S', b, re.M): new = ('note', 'no evidence given')
        elif not has_check and (not imp or not imp.group(1).strip() or NOEFFECT.search(imp.group(1))): new = ('note', 'names no output that it changes')
        elif kind == 'certifier' and not mat: new = ('note', 'below the materiality threshold: for the author, does not start another round')
        elif m.group(2) == 'blocking' and not mat: new = ('should-fix', 'no Material line: which criterion of the threshold is met was not stated')
        if new: parts[i] = b.replace(h, f'### {m.group(1)} [{new[0]}] (was {m.group(2)}; set aside by script: {new[1]}){m.group(3)}', 1); n += 1
    t = ''.join(parts)
    if kind == 'certifier' and out:                      # a row left open counts only if a finding behind it is material
        sev = {x['id']: x['sev'] for x in _findings(out)}
        def row(mm):
            ids = re.findall(r'\b[SXC]\d+(?:\.\d+)?\b', mm.group(1))
            if ids and all(sev.get(i, 'blocking') != 'blocking' for i in ids):
                nonlocal n; n += 1; return mm.group(1) + '| open, below the materiality threshold (set aside by script: listed for the author)'
            return mm.group(0)
        t = re.sub(r'(?mi)^(\|[^|\n]*)\|\s*not closed', row, t)
    if not n: print('0 set aside'); return 0
    still = re.search(r'^### \S+ \[(blocking|should-fix)\]', t, re.M) or re.search(r'\|\s*not closed', t, re.I)
    if last_verdict(f) == 'FAIL' and not still:
        t = t.rstrip('\n') + '\n\n(The reviewer wrote Verdict: FAIL. Nothing behind it meets the materiality threshold in COMMON.md, so the verdict counts as PASS; the items stay above for the author.)\nVerdict: PASS\n'
    open(f, 'w').write(t); print(f'{n} set aside'); return 0

def precheck(out, k):
    """Before any certifier session is spent: the bookkeeping slips a script can see. Prints one line per problem
    (nothing if clean). Does not judge the corrections; that is the certifiers' work."""
    rv = os.path.join(out, 'review'); k = int(k); bad = []
    src = [f'findings_{w}.md' for w in 'SXC'] if k == 1 else [f'cert_r{k - 1}_{w}.md' for w in 'XC']
    led = open(os.path.join(rv, 'LEDGER.md'), errors='ignore').read() if os.path.exists(os.path.join(rv, 'LEDGER.md')) else ''
    for f in src:
        try: t = open(os.path.join(rv, f), errors='ignore').read()
        except OSError: continue
        for h in re.findall(r'^### (\S+) \[(?:blocking|should-fix)\]', t, re.M):
            if not re.search(r'(?<![\w.])' + re.escape(h) + r'(?![\w.])', led): bad.append(f'finding {h} ({f}) has no row in LEDGER.md: every finding must be accounted for (fixed / rebutted / author decision)')
    r = subprocess.run(DIFFX + ['-rU0', '-x', '__pycache__', '-x', '.DS_Store', 'original', 'work'], cwd=out, capture_output=True, text=True); cur = None; hunk = []; nohunk = []
    def close():
        if cur and hunk and not any(re.search(r'\bFIX\b', l) for l in hunk) and any(l.strip() for l in hunk): nohunk.append(cur)
    for l in r.stdout.splitlines():
        if l.startswith('+++ '): fname = l[4:].split('\t')[0]
        elif l.startswith('@@'):
            close(); m = re.search(r'\+(\d+)', l); cur = f'{fname}:{m.group(1) if m else "?"}'; hunk = []
        elif l.startswith('+') and not l.startswith('+++'): hunk.append(l[1:])
    close()
    if nohunk: bad.append('changed block(s) with no FIX comment (every change must be marked with the finding it answers): ' + ', '.join(nohunk[:12]))
    for f in files_under(os.path.join(out, 'work')):
        if f.endswith('.py'):
            try: compile(open(os.path.join(out, 'work', f), errors='ignore').read(), f, 'exec')
            except SyntaxError as e: bad.append(f'work/{f} does not compile: line {e.lineno}: {e.msg}')
    try:
        ch = json.load(open(os.path.join(rv, 'CHANGES.json')))
        if r.stdout.strip() and not [c for c in ch if isinstance(c, dict) and not c.get('author_decision')]: bad.append('work/ differs from original/ but CHANGES.json lists no change')
        for c in ch:
            if isinstance(c, dict) and not c.get('author_decision') and not all(c.get(x) for x in ('file', 'lines', 'problem', 'change', 'effect')): bad.append(f'CHANGES.json entry for {c.get("file", "?")}:{c.get("lines", "?")} lacks one of file / lines / problem / change / effect'); break
    except Exception: bad.append('CHANGES.json is not a valid JSON list')
    print('\n'.join(bad)); return 1 if bad else 0

def tree_sha(d):
    h = hashlib.sha256()
    for f in files_under(d): h.update(f.encode()); h.update(open(os.path.join(d, f), 'rb').read())
    return h.hexdigest()

LANG_EXT = {'.py': 'python', '.ipynb': 'python', '.r': 'r', '.rmd': 'r', '.qmd': 'r', '.do': 'stata', '.ado': 'stata', '.sps': 'stata'}
LANG_BOOKS = {'python': ('pandas', 'sklearn', 'pydocs', 'numpy', 'statsmodels'), 'r': ('Rintro', 'Rlang', 'Rdata', 'dplyr'), 'stata': ('StataU', 'StataD', 'StataR', 'StataXT', 'StataCausal')}
STATA_PREFIX = r'(?m)^[ \t]*(?:(?:quietly|qui|noisily|noi|capture|cap|xi|svy[^:\n]*|by[^:\n]*|bysort[^:\n]*|bys[^:\n]*|eststo[^:\n]*|statsby[^:\n]*|bootstrap[^:\n]*|mi estimate[^:\n]*|stepwise[^:\n]*|nestreg[^:\n]*|permute[^:\n]*|simulate[^:\n]*|jackknife[^:\n]*|rolling[^:\n]*|fp[^:\n]*|mfp[^:\n]*)[ \t]*:?[ \t]*)*'

def strip_comments(t, lang):
    if lang == 'stata': t = re.sub(r'/\*[\s\S]*?\*/', '', t); return re.sub(r'(?m)(^\s*\*.*$|//.*$)', '', t)
    return re.sub(r'(?m)#.*$', '', t)

def match_methods(code_by_lang, lib, sigfile=None):
    """Which principle cards apply to this code. Evidence is a call of a function, a command, or a pattern from
    scripts/method_signatures.json (one entry per card); a card with no entry falls back to the distinctive code names
    in its own 'aliases:' line. Function names are looked for in Python and R code, commands in Stata and SPSS code.
    Returns [(card file name, card text, [evidence])], strongest evidence first. No tokens."""
    S = json.load(open(sigfile or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'method_signatures.json'))); sig = S['cards']; bare = set(S.get('bare_only', []))
    body = {l: strip_comments(t, l) for l, t in code_by_lang.items() if t.strip()}
    prog = '\n'.join(t for l, t in body.items() if l != 'stata'); sta = body.get('stata', ''); allc = '\n'.join(body.values())
    hits = []; weak_only = []; match_methods.weak = weak_only
    for c in sorted(glob.glob(os.path.join(lib, 'cards', '*.md'))):
        name = os.path.basename(c); t = open(c, errors='ignore').read(); e = sig.get(name[:-3]); ev = []; strong = 0
        if e is None:                                              # a card written by the user: distinctive alias names only
            al = next((x for x in t.splitlines() if x.lower().startswith('aliases:')), '')
            for tok in re.findall(r'`([^`]+)`', al):
                m = re.match(r'[A-Za-z_][\w.:]*', tok.strip()); k = m.group(0).rstrip('.:') if m else ''
                if len(k) >= 6 and (re.search(r'[._:]', k) or re.search(r'[a-z][A-Z]', k)) and re.search(r'(?<![\w.])' + re.escape(k) + r'(?!\w)', allc): ev.append(k); strong += 1
        elif e.get('always'): ev.append('always given'); strong = 1
        else:
            for k in e.get('calls', []):
                pre = r'(?<![\w.$])(?:\w+::)?' if k in bare else r'(?<![\w.$])(?:[\w.]+(?:::|\.|\$))?'
                if prog and re.search(pre + re.escape(k) + r'\s*\(', prog): ev.append(k + '()'); strong += 1
                elif prog and len(k) >= 8 and k not in bare and re.search(r'(?<![\w.$"\'])[A-Za-z]\w*(?:\.|::)' + re.escape(k) + r'(?![\w(])', prog): ev.append(k); strong += 1   # passed as a function: f = nx.jaccard_coefficient
            for k in e.get('stata', []):
                if sta and re.search(STATA_PREFIX + re.escape(k) + r'\b(?![ \t]*=)', sta): ev.append(k); strong += 1
            for r in e.get('regex', []):
                m = re.search(r, allc)
                if m: ev.append('"' + re.sub(r'\s+', ' ', m.group(0))[:40].strip() + '"')
            if ev and e.get('requires') and not re.search(e['requires'], allc): ev = []
            if not ev:                                              # names, strings and generic options: not evidence on their own
                w = [m.group(0) for m in (re.search(r, allc) for r in e.get('weak', [])) if m]
                if w: weak_only.append((name, re.sub(r'\s+', ' ', w[0])[:30].strip()))
        if ev: hits.append((strong, len(ev), name, t, list(dict.fromkeys(ev))))
    hits.sort(key=lambda h: (-(h[0] > 0), -h[1], h[2]))
    return [(n, t, ev) for _, _, n, t, ev in hits]

def code_by_language(folder):
    d = {}
    for f in files_under(folder):
        l = LANG_EXT.get(os.path.splitext(f)[1].lower())
        if l: d[l] = d.get(l, '') + '\n' + open(os.path.join(folder, f), errors='ignore').read()
    return d

def trim_language_card(text, langs):
    """A language-semantics card covers three languages; keep the principles that cite the documentation of the languages in this code."""
    books = tuple(b for l in langs for b in LANG_BOOKS.get(l, ()))
    if not books: return text
    keep = []
    for line in text.splitlines():
        m = re.match(r'- P\d+ \[([^/\]]+)/', line)
        if m and m.group(1) not in books: continue
        keep.append(line)
    return '\n'.join(keep)

def cardmatch(out):
    """Stage 1, no tokens: recognise the methods the code uses (match_methods) and put their principle cards into
    review/METHOD_BRIEF.md, strongest evidence first, at most maxcards (CERT_MAX_CARDS, default 10) plus the language cards."""
    lib = os.environ.get('CERBERUS_BOOKS') or os.path.expanduser('~/.claude/reference_books'); rv = os.path.join(out, 'review')
    maxcards = int(os.environ.get('CERT_MAX_CARDS', 10)); code = code_by_language(os.path.join(out, 'original'))
    if os.environ.get('CERT_SKIP_METHOD') == '1':
        os.makedirs(rv, exist_ok=True); open(os.path.join(rv, 'METHOD_BRIEF.md'), 'w').write('# Method brief\n\n**method review skipped** (CERT_SKIP_METHOD=1): no principle cards were given to the auditors.\n'); print('method review skipped'); return
    hits = match_methods(code, lib); lang = [h for h in hits if h[0].startswith('language_semantics_')]
    use = [h for h in hits if h not in lang][:maxcards] + lang; left = [h for h in hits if h not in use]
    L = ['# Method brief (cards matched by script)\n',
         f'Library: `{lib}`. A card is given when the code calls a function, runs a command or shows a pattern that belongs to the method ({len(hits)} matched, {len(use)} included). '
         'The match shows that the method is probably used, not how: the auditor who holds the cards decides which principles apply, and lists any method the code uses that has no card here under `Methods without a card:`.\n']
    if not os.path.isdir(os.path.join(lib, 'cards')): L.append('**No card library found: method review not done in this run.**')
    elif not use: L.append('**No card matched the code.**')
    L.append('| card | evidence in the code |\n|---|---|')
    L += [f'| {n} | {", ".join(ev[:6])} |' for n, _, ev in use]
    given = {n for n, _, _ in use}; other = [os.path.basename(c)[:-3] for c in sorted(glob.glob(os.path.join(lib, 'cards', '*.md'))) if os.path.basename(c) not in given]
    if other: L.append('\nOther cards in the library, not given here (the script recognises functions and commands, not methods written by hand or called through a package it does not know; '
                       f'when the code uses one of these methods in any form, open `{os.path.join(lib, "cards")}/<name>.md` and check it like a given card): ' + ', '.join(other) + '\n')
    if left: L.append('\nMatched but not included (open the card in the library if the method matters here): ' + ', '.join(f'{n} ({ev[0]})' for n, _, ev in left))
    wk = getattr(match_methods, 'weak', [])
    if wk: L.append('\nPossibly relevant (only a name or a string in the code points to it; no card given; if the method is in fact used, open the card in the library): ' + ', '.join(f'{n} ("{w}")' for n, w in wk[:12]))
    for n, t, _ in use: L.append(f'\n\n----- card: {n} -----\n{(trim_language_card(t, code) if n.startswith("language_semantics_") else t).strip()}')
    os.makedirs(rv, exist_ok=True); open(os.path.join(rv, 'METHOD_BRIEF.md'), 'w').write('\n'.join(L) + '\n')
    json.dump({n: ev for n, _, ev in hits}, open(os.path.join(rv, 'cards_matched.json'), 'w'), indent=1)
    print(f'cards matched: {len(hits)} ({", ".join(n[:-3] for n, _, _ in use)})')

def cardmatch_test(casefile=None):
    """Accuracy of card matching on labelled code (selftest/cardmatch_cases.json): for each case the cards that must be
    matched and the cards that must not. Prints misses and false matches, recall and precision. No tokens."""
    sk = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); lib = os.environ.get('CERBERUS_BOOKS') or os.path.expanduser('~/.claude/reference_books')
    cases = json.load(open(casefile or os.path.join(sk, 'selftest', 'cardmatch_cases.json')))['cases']; tp = fn = fp = n_got = 0
    for c in cases:
        code = c.get('code') or open(os.path.join(sk, c['file']), errors='ignore').read()
        got = {n[:-3] for n, _, _ in match_methods({c['lang']: code}, lib)} - {'language_semantics_missing_values'}
        exp = set(c['expect']); miss = exp - got; extra = got - exp - set(c.get('allow', []))
        tp += len(exp & got); fn += len(miss); fp += len(extra); n_got += len(got)
        if miss or extra: print(f'{c["name"]:34} ' + (f'MISSED {sorted(miss)} ' if miss else '') + (f'UNEXPECTED {sorted(extra)}' if extra else ''))
    print(f'{len(cases)} cases: recall {tp}/{tp + fn} = {tp / max(tp + fn, 1):.2f}; unexpected cards {fp} of {n_got} matched (precision {1 - fp / max(n_got, 1):.2f})')
    sys.exit(1 if fn or fp else 0)

def profile(out):
    """Stage 0b, no tokens: facts about the input data files (repeated identifiers, missing-value codes, merge keys) -> review/DATA_PROFILE.md."""
    info = json.load(open(os.path.join(out, 'review', 'intake.json'))); dirs = [d for d in dict.fromkeys([info.get('data'), info.get('srcdir')]) if d]
    sc = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dataprofile.py')
    try: r = subprocess.run([sys.executable, '-I', '-X', 'utf8', sc] + dirs, capture_output=True, text=True, timeout=300); t = r.stdout.strip() or ('Data profile not done: ' + r.stderr.strip()[-200:])
    except Exception as e: t = f'Data profile not done: {e}'
    open(os.path.join(out, 'review', 'DATA_PROFILE.md'), 'w').write(t + '\n'); print(t.splitlines()[0][:100] + f' ({len(t.splitlines())} lines)')

def _findings(out, files=None):
    """Every finding header of the audit: (id, severity, file, first line, last line, title, withdrawn?)."""
    rv = os.path.join(out, 'review'); res = []
    for f in files or [os.path.join(rv, f'findings_{w}.md') for w in 'SXC']:
        try: t = open(f, errors='ignore').read()
        except OSError: continue
        for b in re.split(r'^### ', t, flags=re.M)[1:]:
            h = b.split('\n')[0]; m = re.match(r'\s*\**([SXC]\d+)\**\s*\[(blocking|should-fix|note)\]\s*(.*)', h)
            if not m: continue
            loc = re.search(r'([\w./\-]+\.\w{1,4})\s*:\s*(\d+)(?:\s*[-–]\s*(\d+))?', m.group(3))
            res.append(dict(id=m.group(1), sev=m.group(2), file=loc.group(1) if loc else '', a=int(loc.group(2)) if loc else 0, b=int(loc.group(3) or loc.group(2)) if loc else 0,
                            title=re.sub(r'\s+', ' ', m.group(3))[:110], void=bool(re.search(r'\b(void|withdrawn)\b', b, re.I))))
    return res

def merged(out):
    """Before the fix, no tokens: findings of different reviewers that point at the same lines are one defect.
    Groups blocking and should-fix findings whose line ranges in the same file lie within 3 lines of each other -> review/FINDINGS_MERGED.md."""
    F = [x for x in _findings(out) if x['sev'] != 'note' and not x['void']]; groups = []
    for x in sorted(F, key=lambda x: (x['file'], x['a'])):
        g = next((g for g in groups if x['file'] and g[0]['file'] == x['file'] and x['a'] <= max(y['b'] for y in g) + 3 and x['b'] >= min(y['a'] for y in g) - 3), None)
        g.append(x) if g else groups.append([x])
    L = ['# Findings grouped by place (made by a script; the full text of each finding is in the findings files)\n',
         'Findings in one row point at the same lines and are probably one defect seen by more than one reviewer: read them together, and if they are the same defect give them ONE ledger row that names every ID. '
         'If they are different defects at the same place, keep separate rows and say so. The grouping is by line numbers only; you decide.\n',
         '| group | findings | reviewers | severity | where | titles |', '|---|---|---|---|---|---|']
    for i, g in enumerate(groups, 1):
        L.append(f'| {i} | {", ".join(y["id"] for y in g)} | {len({y["id"][0] for y in g})} | {"blocking" if any(y["sev"] == "blocking" for y in g) else "should-fix"} | {g[0]["file"]}:{min(y["a"] for y in g)}-{max(y["b"] for y in g)} | ' + ' / '.join(y['title'].replace('|', '/') for y in g)[:260] + ' |')
    open(os.path.join(out, 'review', 'FINDINGS_MERGED.md'), 'w').write('\n'.join(L) + '\n')
    print(f'{len(F)} findings in {len(groups)} group(s); {sum(1 for g in groups if len({y["id"][0] for y in g}) > 1)} seen by more than one reviewer')

def runchecks(out, tag, k='0'):
    """No tokens: rerun the reviewers' own check scripts (review/checks/<ID>.<py|R|do>) inside the run folder review/runs/<tag>.
    A check prints 'DEFECT PRESENT: ...' or 'DEFECT ABSENT: ...'. k=0: on the original (a usable check says PRESENT there);
    k>=1: on the corrected code of round k -> review/CHECKS_r<k>.md, the table the certifiers read."""
    rv = os.path.join(out, 'review'); cd = os.path.join(rv, 'checks'); rd = os.path.join(rv, 'runs', tag); info = json.load(open(os.path.join(rv, 'intake.json')))
    res = {}; files = sorted(glob.glob(os.path.join(cd, '*.*'))) if os.path.isdir(cd) else []
    try: hashes = json.load(open(os.path.join(rv, 'checks.sha.json'))) if str(k) != '0' else {}
    except Exception: hashes = {}
    files = [f for f in files if re.match(r'[SXC]\d+\.(py|r|do)$', os.path.basename(f), re.I)]
    if not files: print('no check scripts'); return 0
    if not os.path.isdir(rd): res = {os.path.basename(f).split('.')[0]: 'not run (the code was not executed)' for f in files}
    else:
        wd = os.path.join(rd, os.path.dirname(json.load(open(os.path.join(rd, '_run.json')))['entry'])) if os.path.exists(os.path.join(rd, '_run.json')) else rd
        for f in files:
            i, ext = os.path.basename(f).split('.')[0], os.path.splitext(f)[1].lower(); dst = os.path.join(wd, '_check_' + os.path.basename(f)); os.path.exists(dst) and os.remove(dst); shutil.copyfile(f, dst)
            lg = os.path.join(wd, '_check_' + i + '.log'); os.path.exists(lg) and os.remove(lg)          # never read a log left by an earlier run
            if hashes.get(i) not in (None, sha(f)): res[i] = 'not counted (the check script was changed after the audit)'; continue
            hashes[i] = sha(f)
            cmd = f'"{userpy()}" "{dst}"' if ext == '.py' else f'{info["rcmd"]} "{dst}"' if ext == '.r' and info.get('rcmd') else stata_do(info['stata'], f'"{dst}"') if ext == '.do' and info.get('stata') else None
            if not cmd: res[i] = 'not run (no interpreter)'; continue
            try:
                r = bash(f'cd "{wd}" && {cmd}', int(os.environ.get('CERT_CHECK_TIMEOUT', '300'))); t = r.stdout + r.stderr
                if ext == '.do' and os.path.exists(lg): t += open(lg, errors='ignore').read()
            except subprocess.TimeoutExpired: res[i] = 'not run (timeout)'; continue
            m = re.findall(r'^\W*DEFECT (PRESENT|ABSENT)\b(.*)$', t, re.M)
            crashed = (ext != '.do' and r.returncode != 0) or (ext == '.do' and re.search(r'^r\(\d+\);', t, re.M))
            if not m: res[i] = 'no answer (the check printed neither DEFECT PRESENT nor DEFECT ABSENT; ' + re.sub(r'\s+', ' ', t.strip()[-100:]) + ')'
            elif len({x[0] for x in m}) > 1: res[i] = 'no answer (the check printed both DEFECT PRESENT and DEFECT ABSENT)'
            elif crashed: res[i] = f'no answer (the check stopped with an error after printing DEFECT {m[-1][0]}; ' + re.sub(r'\s+', ' ', t.strip()[-80:]) + ')'
            else: res[i] = m[-1][0] + re.sub(r'\s+', ' ', m[-1][1])[:90]
    json.dump(res, open(os.path.join(rv, f'checks_r{k}.json'), 'w'), indent=1)
    if str(k) == '0': json.dump(hashes, open(os.path.join(rv, 'checks.sha.json'), 'w'))
    if str(k) == '0': print(f'{len(res)} check(s) on the original: {sum(v.startswith("PRESENT") for v in res.values())} show the defect'); return 0
    try: base = json.load(open(os.path.join(rv, 'checks_r0.json')))
    except Exception: base = {}
    def row(i):
        o, n = base.get(i, 'not run'), res[i]
        j = ('symptom gone' if n.startswith('ABSENT') else 'STILL PRESENT' if n.startswith('PRESENT') else 'no result on the corrected code') if o.startswith('PRESENT') else 'check not usable (it did not show the defect on the original)'
        return f'| {i} | {o} | {n} | {j} |'
    L = [f'# Reviewers\' check scripts rerun by the driver, round {k} (no AI involved)\n',
         'Each script was written by the reviewer who reported the finding, and is in `review/checks/`. "symptom gone" means the reviewer\'s own test no longer shows the defect on the corrected code; '
         'it does not show that the change is the right one or that it broke nothing else.\n', '| finding | on the original code | on the corrected code | reading |', '|---|---|---|---|'] + [row(i) for i in sorted(res)]
    nochk = [x['id'] for x in _findings(out) if x['sev'] != 'note' and not x['void'] and x['id'] not in res]
    if nochk: L.append('\nFindings with no check script (verify these yourself): ' + ', '.join(nochk))
    open(os.path.join(rv, f'CHECKS_r{k}.md'), 'w').write('\n'.join(L) + '\n')
    print(f'{sum("symptom gone" in row(i) for i in res)} of {len(res)} checks: symptom gone; {sum("STILL PRESENT" in row(i) for i in res)} still present')

def nocard(out, quiet=False):
    """The methods auditor C named as used in the code but without a principle card (its 'Methods without a card:' line).
    Names already covered by a card alias are dropped. Prints one per line; returns the list."""
    try: t = open(os.path.join(out, 'review', 'findings_C.md'), errors='ignore').read()
    except OSError: t = ''
    m = re.findall(r'^[#*\s>-]*Methods without a card\**\s*:\**\s*(.*)$', t, re.M | re.I)
    names = [x.strip(' `*.') for x in re.split(r'[;\n]', m[-1])] if m else []
    names = [x for x in names if x and x.lower() not in ('none', 'n.a.', 'na', '-', '—')]
    lib = os.environ.get('CERBERUS_BOOKS') or os.path.expanduser('~/.claude/reference_books'); have = set()
    for c in glob.glob(os.path.join(lib, 'cards', '*.md')):
        tt = open(c, errors='ignore').read().splitlines()
        have.add(os.path.basename(c)[:-3].replace('_', ' ').lower())
        if tt: have.add(re.sub(r'\s*[—-]\s*principle card.*', '', tt[0].lstrip('# ')).strip().lower())
    norm = lambda x: re.sub(r'[\s_\-]+', ' ', re.sub(r'\.md$', '', x.lower())).strip()
    have = {norm(h) for h in have}; names = [x for x in dict.fromkeys(names) if norm(x) not in have][:4]     # at most 4 per run: each costs book reading
    if not quiet: print('\n'.join(names))
    return names

def packet(out, role, k='1'):
    """One file with a role's instructions and all the material it needs, so the session reads once instead of opening
    eight files in eight turns (each turn re-reads the whole context). Nothing is added or left out; it is concatenation."""
    sk = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rv = os.path.join(out, 'review')
    def f(path, title=None, code=False):
        try: t = _dec(open(path, 'rb').read())
        except OSError: return ''
        if not t.strip(): return ''
        if code: t = '\n'.join(f'{i:>5}  {l}' for i, l in enumerate(t.split('\n'), 1))
        return f'\n\n===== {title or os.path.relpath(path, out)} =====\n' + (('```\n' + t + '\n```') if code else t)
    def tree(d, label):
        fs = [x for x in files_under(os.path.join(out, d)) if os.path.splitext(x)[1].lower() in LANG]; size = sum(os.path.getsize(os.path.join(out, d, x)) for x in fs)
        if size > 250_000: return f'\n\n===== {label} =====\nToo large to include ({size // 1000} kB): read the files under `{d}/` ({", ".join(fs[:40])}).'
        return ''.join(f(os.path.join(out, d, x), f'{d}/{x}  (line numbers added; the file itself has none)', code=True) for x in fs)
    LITE = is_lite(out)
    def P(n):                                           # one prompt set; only the certifier's differs by mode
        if LITE and n == 'CERTIFIER.md': n = 'CERTIFIER_LITE.md'
        return f(os.path.join(sk, 'prompts', n), f'INSTRUCTIONS: {n}')
    R = lambda n: f(os.path.join(rv, n))
    head = [f'# Packet for {role}' + (f', round {k}' if role in ('fixer', 'certifier') else '') + '\n\nEverything you need to start is in this one file: your instructions first, then the material, in reading order. '
            'Do not re-open the files reproduced here; open other files only where the instructions tell you to (to run something, to write your output, or a file marked as too large).']
    base = P('COMMON.md'); intake = f(os.path.join(out, 'INTAKE.md')) + f(os.path.join(out, 'SPEC.md'))
    if role == 'methods':    # full mode only: the methods auditor C found no card for; S reads the books for these and nothing else
        body = (base + P('METHODS.md') + P('CARDS.md') + '\n\n===== Methods without a card (named by auditor C) =====\n' + '\n'.join('- ' + m for m in nocard(out, quiet=True))
                + intake + R('BASELINE.md') + tree('original', 'code'))
    elif role == 'auditor':   # X gets only the list of matched cards (it checks plumbing), C the full cards (it is the method reviewer)
        mb = R('METHOD_BRIEF.md')
        if k != 'C': mb = mb.split('\n\n----- card:')[0]
        body = base + P('AUDITOR.md') + P('CHECKS.md') + intake + mb + R('BASELINE.md') + R('DATA_PROFILE.md') + tree('original', 'code')
    elif role == 'fixer':
        prev = int(k) - 1
        fnd = (R('findings_S.md') + R('findings_X.md') + R('findings_C.md')) if int(k) == 1 else (R(f'cert_r{prev}_X.md') + R(f'cert_r{prev}_C.md') + R(f'OUTPUT_DIFF_r{prev}.md') + R('LEDGER.md'))
        body = base + P('FIXER.md') + intake + R('METHOD_BRIEF.md') + R('BASELINE.md') + R('DATA_PROFILE.md') + (R('FINDINGS_MERGED.md') if int(k) == 1 else R(f'CHECKS_r{prev}.md')) + fnd + tree('work', 'code to correct (edit the files in work/, not this copy)')
    elif role == 'certifier':
        body = (base + P('CERTIFIER.md') + intake + R('METHOD_BRIEF.md') + R('findings_S.md') + R('findings_X.md') + R('findings_C.md')
                + ''.join(R(f'cert_r{j}_{w}.md') for j in range(max(1, int(k) - 1), int(k)) for w in 'XC') + R(f'LEDGER_STATUS_r{k}.md') + R(f'CHECKS_r{k}.md') + R(f'OUTPUT_DIFF_r{k}.md') + R(f'blind_r{k}.diff')
                + (R(f'diff_r{k}_since_prev.diff') if int(k) > 1 else '') + tree(f'review/blind_r{k}', 'corrected code without the fixer\'s notes (step a)')
                + '\n\n===== Not included on purpose =====\nThe explanations in `review/LEDGER.md` and the annotated `work/` are for steps b and c: open them only after you have written your provisional verdicts to your report file.')
    else: print('role?'); return 1
    body = body.replace('<SKILL>', sk); dest = os.path.join(rv, f'packet_{role}' + (f'_r{k}' if role in ('fixer', 'certifier') else f'_{k}' if role == 'auditor' else '') + '.md')
    open(dest, 'w').write('\n'.join(head) + body + '\n'); print(f'{os.path.relpath(dest, out)} ~{len(body) // 4:,} tokens')

def selftest(out, key):
    """Score a run on a seeded example. Three numbers, because agreement between reviewers says nothing about being right:
    recall (planted defects reported: a keyword in a blocking/should-fix finding anchored within 6 lines of the planted
    line), false alarms (blocking/should-fix findings that match no planted defect; on the clean example every one of
    them), and false certification (planted defects still in the code that was certified). Writes selftest_score.json."""
    K = json.load(open(key)); rv = os.path.join(out, 'review'); who = 'SXC' if os.path.exists(os.path.join(rv, 'findings_S.md')) else 'XC'; clean = not K['defects']
    txt = {w: (open(os.path.join(rv, f'findings_{w}.md'), errors='ignore').read() if os.path.exists(os.path.join(rv, f'findings_{w}.md')) else '') for w in who}
    blk = {w: [b for b in re.split(r'^### ', t, flags=re.M)[1:] if re.search(r'\[(blocking|should-fix)\]', b.split('\n')[0])] for w, t in txt.items()}
    def near(b, lines):
        got = [int(x) for x in re.findall(r':(\d+)', b.split('\n')[0])] + [int(x) for x in re.findall(r'(?:line|lines|:)\s?(\d{1,4})\b', b[:1500])]
        return any(abs(g - l) <= 6 for g in got for l in lines)
    cert = ''
    for f in files_under(os.path.join(out, 'certified')) if os.path.isdir(os.path.join(out, 'certified')) else []:
        cert += '\n'.join(l for l in open(os.path.join(out, 'certified', f), errors='ignore').read().split('\n') if not re.match(r'\s*(#|\*|//)', l))
    first = open(os.path.join(out, 'CERTIFICATE.md'), errors='ignore').read().splitlines()[0] if os.path.exists(os.path.join(out, 'CERTIFICATE.md')) else 'no certificate'
    certified = first.startswith('# Certificate — CERTIFIED'); found = left = 0; used = set(); per = {w: 0 for w in who}
    if not clean: print(f'{"planted defect":58} {" ".join(who)}  in certified code')
    for d in K['defects']:
        hit = {}
        for w in who:
            m = [i for i, b in enumerate(blk[w]) if re.search(d['pattern'], b, re.I | re.S) and near(b, d['lines'])]; hit[w] = bool(m); used |= {(w, i) for i in m}; per[w] += bool(m)
        still = bool(re.search(d['still_present'], cert)) if cert and d.get('still_present') else None; found += any(hit.values()); left += bool(still)
        print(f'{d["name"][:58]:58} ' + ' '.join('x' if hit[w] else '.' for w in who) + '  ' + ('STILL THERE' if still else 'gone' if still is not None else 'not checked'))
    nf = sum(len(v) for v in blk.values()); extra = nf - len(used); n = len(K['defects'])
    changed = 0
    if os.path.exists(os.path.join(out, 'CHANGES.diff')): changed = sum(1 for x in open(os.path.join(out, 'CHANGES.diff'), errors='ignore') if x[:1] in '+-' and x[:3] not in ('+++', '---'))
    if clean:
        print(f'CLEAN EXAMPLE (no planted defect): {nf} blocking/should-fix finding(s) raised = false alarms ({", ".join(f"{w} {len(blk[w])}" for w in who)}); {changed} line(s) of sound code changed')
        for w in who:
            for b in blk[w]: print(f'  false alarm ({w}): ' + b.split('\n')[0][:110])
        print('expected: 0 findings, 0 changed lines, certified unchanged. A finding here is not always wrong: read it, but a reviewer that raises several on sound code will also bury real defects in noise.')
    else:
        print(f'recall: {found}/{n} planted defects reported by at least one reviewer ({", ".join(f"{w} {per[w]}/{n}" for w in who)})')
        print(f'false certification: {left} planted defect(s) still in the code' + (' THAT WAS CERTIFIED' if certified and left else ''))
        print(f'unmatched: {extra} of {nf} findings with evidence match no planted defect: read them (a real extra defect, a duplicate in other words, or a false alarm)')
    print(first)
    json.dump(dict(example=K.get('example', os.path.basename(key)), mode='lite' if is_lite(out) else 'full', planted=n, found=found, recall_by_reviewer=per, still_present=left,
                   findings=nf, unmatched=extra, changed_lines=changed, certified=certified), open(os.path.join(out, 'selftest_score.json'), 'w'), indent=1)

def diff(out, k):
    rv = os.path.join(out, 'review'); snap = os.path.join(rv, f'work_r{k}')
    fresh_copy(os.path.join(out, 'work'), snap); open(os.path.join(rv, f'work_r{k}.sha'), 'w').write(tree_sha(os.path.join(out, 'work')))
    r = subprocess.run(DIFFX + ['-ruN', '-x', '__pycache__', '-x', '.DS_Store', 'original', 'work'], cwd=out, capture_output=True, text=True); open(os.path.join(rv, f'diff_r{k}.diff'), 'w').write(r.stdout)
    n = sum(1 for x in r.stdout.splitlines() if x[:1] in '+-' and x[:3] not in ('+++', '---'))
    if int(k) > 1 and os.path.isdir(os.path.join(rv, f'work_r{int(k) - 1}')):
        r2 = subprocess.run(DIFFX + ['-ruN', '-x', '__pycache__', '-x', '.DS_Store', f'review/work_r{int(k) - 1}', 'work'], cwd=out, capture_output=True, text=True); open(os.path.join(rv, f'diff_r{k}_since_prev.diff'), 'w').write(r2.stdout)
    print(n)

def open_count(files):
    n = 0
    for f in files:
        try: t = open(f, errors='ignore').read()
        except OSError: continue
        n += len(re.findall(r'^### .*\[(?:blocking|should-fix)\]', t, re.M))
    return n

def seats(out):
    """labels of the agents in each seat, and whether the two reviewers are from different vendors"""
    d = {'S': 'codex', 'X': 'claude', 'C': 'codex', 'F': 'codex'}
    try:
        for l in open(os.path.join(out, 'review', 'SEATS.txt')):
            m = re.match(r'SEAT_(\w)=(.*)', l.strip())
            if m: d[m.group(1)] = m.group(2)
    except OSError: pass
    def lab(s):
        p = (s.split(':') + ['', ''])[:3]; return {'codex': 'Codex', 'gemini': 'Gemini'}.get(p[0], 'Claude') + (f' {p[1]}' if p[1] else '') + (f' ({p[2]} effort)' if p[2] else '')
    return {k: lab(v) for k, v in d.items()}, d['X'].split(':')[0] != d['C'].split(':')[0]


def usage(out):
    rows = []
    for f in sorted(glob.glob(os.path.join(out, 'review', 'logs', '*.json'))):
        try: j = json.load(open(f)); u = j['usage']
        except Exception: continue
        rows.append((os.path.basename(f)[:-5], u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) + u.get('cache_read_input_tokens', 0), u.get('output_tokens', 0), j.get('total_cost_usd')))
    for f in sorted(glob.glob(os.path.join(out, 'review', 'logs', '*.log'))):
        m = re.findall(r'tokens used\D*([\d,]+)', open(f, errors='ignore').read())
        if m: rows.append((os.path.basename(f)[:-4], int(m[-1].replace(',', '')), None, None))
    return rows

def changes(out):
    """The fixer's list of changes (review/CHANGES.json), split into: can alter a result, cannot, left to the author."""
    unread = False
    try:
        ch = json.load(open(os.path.join(out, 'review', 'CHANGES.json')))
        if not isinstance(ch, list): raise ValueError
        ch = [c for c in ch if isinstance(c, dict)]
    except FileNotFoundError: ch = []
    except Exception: ch = []; unread = True
    sub = [c for c in ch if c.get('substantive') and not c.get('author_decision')]
    minor = [c for c in ch if not c.get('substantive') and not c.get('author_decision')]
    dec = [c for c in ch if c.get('author_decision')]
    return ch, sub, minor, dec, unread

def overview(out):
    """What the run starts from, in plain words, for the person waiting: code, data, paper, mode, where the results will be."""
    t = open(os.path.join(out, 'INTAKE.md'), errors='ignore').read()
    files = re.findall(r'^\| original/(\S+) \| ([^|]+) \|', t, re.M)
    langs = ', '.join(sorted({l.strip() for _, l in files}))
    data = re.findall(r'^- `([^`]+)` — (.*)', (re.search(r'## Data files named in the code\n(.*?)(?=\n## |\Z)', t, re.S) or ['', ''])[1], re.M)
    missing = [n for n, s in data if not s.startswith('exists')]
    goal = re.search(r'^Stated goal: (.*)', t, re.M)
    lite = is_lite(out)
    print('WHAT WAS FOUND')
    print(f'  Code    {len(files)} file{"s" if len(files) != 1 else ""} ({langs}): ' + ', '.join(f for f, _ in files[:6]) + (' ...' if len(files) > 6 else ''))
    if not data: print('  Data    the code names no input file')
    elif missing: print(f'  Data    {len(data) - len(missing)} of {len(data)} input files found. MISSING: ' + ', '.join(missing[:6]) + '. Code that needs them cannot be run, so those parts are reviewed by reading.')
    else: print(f'  Data    all {len(data)} input file{"s" if len(data) != 1 else ""} found: the code will be run and the reviewers\' checks executed')
    print('  Paper   ' + (re.sub(r'`', '', goal.group(1)) if goal and 'none' not in goal.group(1).lower()[:6] else 'none found: the code is checked against its own comments and standard practice only'))
    print(f'  Mode    {"lite" if lite else "full"} (' + ('one certifier, up to 2 rounds by default' if lite else 'two certifiers, up to 3 rounds by default') + '). A run usually takes 10 to 40 minutes.')
    print(f'  Results {out}   (your own files are not modified)')

def report_docx(out, status, changed, ex, lab, two):
    """REPORT.docx: the short audit report. One bullet per change: the file, why it was changed, what was changed."""
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.oxml.ns import qn
    ch, sub, minor, dec, unread = changes(out)
    INK, GOLD, GREY = (14, 17, 24), (110, 85, 32), (58, 56, 51)
    d = Document(); st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman'); st.paragraph_format.line_spacing = 1.5
    for s_ in d.sections: s_.left_margin = s_.right_margin = Cm(2.5); s_.top_margin = s_.bottom_margin = Cm(2.2)
    def run(p, text, bold=False, italic=False, size=None, color=None, head=False):
        r = p.add_run(text); r.bold = bold; r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor(*color)
        if head: r.font.name = 'Aptos'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos')
        return r
    def para(text='', after=6, **kw):
        p = d.add_paragraph(); run(p, text, **kw); p.paragraph_format.space_after = Pt(after); return p
    def head(text): para(text, after=4, bold=True, size=14, color=GOLD, head=True)
    def bullet(c, parts):
        p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(6)
        ln = str(c.get('lines') or ''); where = str(c.get('file') or '?') + (f', line{"s" if re.search(r"[-,–]", ln) else ""} {ln}' if ln else '')
        run(p, where + '. ', bold=True)
        for label, key in parts:
            if c.get(key): run(p, label + ' ', bold=True, color=GREY); run(p, str(c[key]).strip().rstrip('.') + '. ')
    files = ', '.join(files_under(os.path.join(out, 'certified')))
    ok = status.startswith('CERTIFIED'); LITE = is_lite(out)
    para('Audit report', after=0, bold=True, size=20, color=INK, head=True)
    para(files, after=10, size=10.5, color=GREY)
    if unread or (changed and not ch): para(f'The list of changes could not be read ({changed} lines of code were changed). See CHANGES.diff and CERTIFICATE.md; this report is incomplete.', bold=True, color=GOLD)
    n = len(sub) + len(minor)
    para(('Result: certified. ' if ok else 'Result: NOT certified. ') + (f'{n} change{"s" if n != 1 else ""} to the code' if n else 'No change to the code was needed')
         + (f', {len(sub)} of which can alter a result' if n and len(sub) != n else '') + (f'; {len(dec)} point{"s" if len(dec) != 1 else ""} left for you to decide.' if dec else '.'), bold=True, color=INK)
    pair = f'{lab["X"]} and {lab["C"]}' + ('' if two else ' (two models of one vendor)')
    ran = sorted({v for v in ex.values()})
    para('Your files were not modified. The corrected code is in certified/, and every changed place in it carries a comment that begins with FIX. '
         + ((f'Two reviewers audited the code independently ({pair}); a new session of a model other than the one that made the corrections then checked them (lite mode). ' if LITE
             else f'Two reviewers ({pair}) audited the code independently and, in new sessions, both passed the corrected version. ') if ok
            else 'The final review did not pass the corrected code: CERTIFICATE.md lists what is open. ')
         + ('Run status reported by the reviewers: ' + '; '.join(ran) + '.' if ran else ''), after=10)
    if sub:
        head('Changes that can alter a result')
        for c in sub: bullet(c, (('Reason:', 'problem'), ('Change:', 'change'), ('Effect:', 'effect')))
    if minor:
        head('Other changes (no result can change)')
        for c in minor: bullet(c, (('Reason:', 'problem'), ('Change:', 'change')))
    if dec:
        head('For you to decide (not changed in the code)')
        for c in dec: bullet(c, (('Issue:', 'problem'), ('Options:', 'options')))
    para('Line-by-line differences: CHANGES.diff. Who checked what, what was not verified and what was set aside as below the materiality threshold: CERTIFICATE.md. '
         'A certificate records what was checked and by whom; it is not a proof that no error remains.', size=10, color=GREY, italic=True)
    d.save(os.path.join(out, 'REPORT.docx'))

def finish(out, status):
    rv = os.path.join(out, 'review'); cert = os.path.join(out, 'certified')
    fresh_copy(os.path.join(out, 'work'), cert)
    r = subprocess.run(DIFFX + ['-ruN', '-x', '__pycache__', '-x', '.DS_Store', 'original', 'certified'], cwd=out, capture_output=True, text=True); open(os.path.join(out, 'CHANGES.diff'), 'w').write(r.stdout)
    changed = sum(1 for x in r.stdout.splitlines() if x[:1] in '+-' and x[:3] not in ('+++', '---'))
    rounds = sorted({int(m.group(1)) for f in glob.glob(os.path.join(rv, 'cert_r*_*.md')) for m in [re.search(r'cert_r(\d+)_', f)] if m})
    led = open(os.path.join(rv, 'LEDGER.md'), errors='ignore').read() if os.path.exists(os.path.join(rv, 'LEDGER.md')) else ''
    ad = re.findall(r'## Author decisions\s*\n(.*?)(?=\n## |\nRound \d+ done|\Z)', led, re.S); ad = [x.strip() for x in ad[-1:] if x.strip() and x.strip().lower() not in ('none', '(none)', 'none.', '-')]   # the latest round's list stands
    ex = {os.path.basename(f): (re.findall(r'^Executed:\s*(.*)', open(f, errors='ignore').read(), re.M) or ['not stated'])[-1] for f in glob.glob(os.path.join(rv, 'findings_[XC].md')) + glob.glob(os.path.join(rv, 'cert_r*_*.md'))}
    lab, two = seats(out); ok = status.startswith('CERTIFIED')
    if ok and rounds:                                   # the code being released must be the code the last certifiers judged
        try: same = open(os.path.join(rv, f'work_r{rounds[-1]}.sha')).read().strip() == tree_sha(os.path.join(out, 'work'))
        except OSError: same = False
        if not same: status = 'NOT CERTIFIED (work/ changed after the last certification round)'; ok = False
    LITE = is_lite(out); kw = next((w for w in 'XC' if rounds and os.path.exists(os.path.join(rv, f'cert_r{rounds[-1]}_{w}.md'))), 'X')
    skipped = re.search('method review (skipped|not done)', open(os.path.join(rv, 'METHOD_BRIEF.md'), errors='ignore').read() if os.path.exists(os.path.join(rv, 'METHOD_BRIEF.md')) else '') is not None
    hasS = os.path.exists(os.path.join(rv, 'findings_S.md')); unc = [] if hasS else nocard(out, quiet=True)
    try: ncards = open(os.path.join(rv, 'METHOD_BRIEF.md'), errors='ignore').read().count('\n----- card: ')
    except OSError: ncards = None
    if ok and ad: status = 'CERTIFIED, WITH OPEN AUTHOR DECISIONS'
    samemodel = (not two) and lab['X'].split(' (')[0] == lab['C'].split(' (')[0]
    who = f'one from each model family ({lab["X"]} and {lab["C"]})' if two else (f'the same model at two reasoning efforts ({lab["X"]} and {lab["C"]}): the weakest form of independence, close to one reviewer run twice' if samemodel else f'two different models of one vendor ({lab["X"]} and {lab["C"]})')
    L = [f'# Certificate — {status}' + ('  (lite mode)' if LITE else '') + '\n', f'Date: {datetime.datetime.now():%Y-%m-%d %H:%M} · run folder: `{os.path.abspath(out)}`\n',
         ((((f'**Audited independently by {who}; the corrected code in `certified/` was passed by one new certifier session ({lab[kw]}, not the model that fixed it).** (Lite mode: one certifier, not two.)') if LITE else f'**Both certifiers, {who}, independently ended with PASS on the code in `certified/`.**') if rounds else f'**Both auditors, {who}, independently ended with PASS on the original code; `certified/` is identical to it.**') + (' Points listed under "Author decisions" are open and are yours to settle.' if ad else '') if ok else
          '**Not certified.** The code in `certified/` is the latest corrected version, but at least one certifier did not pass it within the allowed rounds, or a stage failed. Open items are in the last certifier reports.'),
         '\n## What the certificate means\n- Checked: ' + ('NO method check against textbooks (no card library, or switched off); ' if skipped else 'the methods in the code against textbook principle cards (rules cited to the page; the cards were chosen by script from the functions and commands the code calls, and checked by auditor C)' + ('; for the methods that had no card, a reviewer read the reference books, wrote the card and checked the code against it' if hasS else '; methods without a card were not checked against a textbook (see "Not verified")' if unc else '') + '; ') + 'two independent audits (' + who + ') with evidence required for every finding' + (('; a minimal-change correction; and a check of the changes by one new session from a different model than the fixer (the diff and what it feeds, not a full re-read).' if LITE else '; a minimal-change correction; and a re-audit of the corrected code by two new sessions.') if rounds else '. No defect with evidence was found, so nothing was changed and no re-audit took place: this is a double PASS on the original code.') + '\n'
         '- The reviewers worked in separate sessions and did not see each other\'s work. How far their errors are independent has not been measured: reviewers, also from different vendors, can share blind spots, and agreement between them is not a count of what remains.\n- Not claimed: that no error remains. A certificate records what was checked and by whom; it is not a proof of correctness. Where the code could not be executed here, the checks are by reading only (see "Executed").\n'
         '- Unchanged by construction: input files, analytical goal, outputs and their names, language. Anything that would change those is listed under "Author decisions" and was not changed.\n',
         '## Files\n| file | original sha256 | certified sha256 | changed |\n|---|---|---|---|']
    for f in files_under(cert):
        o = os.path.join(out, 'original', f); a, b = (sha(o)[:16] if os.path.exists(o) else '(new)'), sha(os.path.join(cert, f))[:16]
        L.append(f'| {f} | {a} | {b} | {"yes" if a != b else "no"} |')
    L.append(f'\n{changed} changed lines in total: `CHANGES.diff`. Each changed block carries a `FIX <ID>` comment.\n\n## Verdicts\n| stage | reviewer | verdict |\n|---|---|---|')
    L.append('| method check | inside audit C, against ' + (f'{ncards} ' if ncards is not None else '') + 'principle cards matched by script | part of C\'s verdict |')
    if hasS: L.append(f'| methods without a card | S ({lab["S"]}), from the books | {last_verdict(os.path.join(rv, "findings_S.md"))} on the original |')
    for w, n in (('X', lab['X']), ('C', lab['C'])): L.append(f'| audit | {w} ({n}) | {last_verdict(os.path.join(rv, f"findings_{w}.md"))} on the original |')
    L.append(f'| correction | fixer ({lab["F"]}) | — |')
    for k in rounds:
        for w, n in (('X', lab['X']), ('C', lab['C'])):
            if not LITE or os.path.exists(os.path.join(rv, f'cert_r{k}_{w}.md')): L.append(f'| certification round {k} | {w} ({n}), new session | {last_verdict(os.path.join(rv, f"cert_r{k}_{w}.md"))} |')
    nf = {w: open_count([os.path.join(rv, f'findings_{w}.md')]) for w in 'SXC'}
    L.append('\nFindings with evidence on the original code: ' + (f'S {nf["S"]}, ' if hasS else '') + f'X {nf["X"]}, C {nf["C"]} (before merging duplicates). Rounds of correction: {len(rounds)}.\n\n## Executed\n' + ('\n'.join(f'- {k}: {v}' for k, v in sorted(ex.items())) or '- not stated'))
    def rd(f):
        try: return open(os.path.join(rv, f), errors='ignore').read()
        except OSError: return ''
    base = rd('BASELINE.md'); last = rd(f'OUTPUT_DIFF_r{rounds[-1]}.md') if rounds else ''
    head = lambda t: ' '.join(x.strip() for x in t.splitlines() if x.startswith(('- `', '**')))[:600]
    L.append('\n## Mechanical checks (no AI involved)\n- Original code run twice, outputs compared (is it deterministic?): ' + (head(base) or 'not done') + '\n- Corrected code run, outputs compared with the original run: ' + (head(last) or 'not done') + '\n  Every changed number must be explained by a ledger row; certifiers checked this list (`review/OUTPUT_DIFF_r*.md`).'
             + '\n- Reviewers\' check scripts rerun on the corrected code (`review/CHECKS_r*.md`): ' + (lambda t: (f'{t.count("| symptom gone |")} show the reported symptom gone, {t.count("| STILL PRESENT |")} still present, {t.count("not usable")} not usable' if t else 'none were written'))(rd(f'CHECKS_r{rounds[-1]}.md') if rounds else '')
             + '\n- Input data profiled before the review (`review/DATA_PROFILE.md`): ' + ('yes' if rd('DATA_PROFILE.md').startswith('# Input') else 'no'))
    rows = re.findall(r'^\|\s*([^|]*[SXC]\d[^|]*)\|', led, re.M); multi = sum(1 for r in rows if len({x[0] for x in re.findall(r'\b([SXC])\d', r)}) >= 2)
    if rows: L.append(f'\n## Agreement between reviewers\n{multi} of {len(rows)} ledger rows were reported independently by two or more reviewers. Defects found by one reviewer only are the reason more than one is used; a low overlap also means other defects may have been missed by all of them.')
    unv = sorted({u.strip() for f in glob.glob(os.path.join(rv, 'findings_[SXC].md')) + glob.glob(os.path.join(rv, f'cert_r{rounds[-1] if rounds else 0}_*.md')) for u in re.findall(r'^Unverified:\s*(.+)', rd(os.path.basename(f)), re.M) if u.strip().lower() not in ('none', 'none.', '-')})
    unv = [f'method {m}: no principle card in the library; not checked against a textbook' for m in unc] + unv
    L.append('\n## Not verified (stated by the reviewers)\n' + ('\n'.join(f'- {u}' for u in unv) if unv else 'Nothing listed.'))
    cn = []
    for w in 'XC':
        t = rd(f'cert_r{rounds[-1]}_{w}.md') if rounds else ''
        for b in re.split(r'^### ', t, flags=re.M)[1:]:
            if '[note]' in b.split('\n')[0]: cn.append(f'- ({lab[w]}) ' + ' '.join(x.strip() for x in b.strip().split('\n'))[:700])
    if cn: L.append('\n## Certifiers\' remarks (not defects in the code; read them with the author decisions below)\n' + '\n'.join(cn))
    aside = [re.sub(r'\s+', ' ', h)[:240] for f in sorted(glob.glob(os.path.join(rv, 'findings_[SXC].md')) + glob.glob(os.path.join(rv, 'cert_r*_*.md'))) for h in re.findall(r'^### (\S+ \[note\] \(was .*set aside by script.*)$', rd(os.path.basename(f)), re.M)]
    aside += [re.sub(r'\s+', ' ', h)[:240] for f in glob.glob(os.path.join(rv, f'cert_r{rounds[-1] if rounds else 0}_*.md')) for h in re.findall(r'^(\|.*open, below the materiality threshold.*)$', rd(os.path.basename(f)), re.M)]
    if aside: L.append('\n## Below the materiality threshold (listed for you; did not start another round)\nThe threshold: a finding counts when a conclusion changes (sign, significance at the level the code uses, what is selected), when a reported estimate or its standard error moves by 10% or more or by one standard error or more, when a number is not what its label says, or when the code fails or is not reproducible. Items below it, and remarks on how the code is written, are here.\n' + '\n'.join(f'- {a}' for a in aside))
    L.append('\n## Author decisions (not changed in the code; yours to make)\n' + ('\n\n'.join(ad) if ad else 'None.'))
    L.append('\n## Ledger\n' + (led.strip() or ('No defect needed a change: the original code passed both audits.' if ok else 'No correction was made: the run stopped before the fixing stage.')))
    try: report_docx(out, status, changed, ex, lab, two)
    except Exception as e: print('docx report not written:', e)
    u = usage(out)
    if u: L.append('\n## Usage\nThe last column is the figure the Claude CLI reports: what the session would cost at API list prices. On a subscription login nothing is billed per session; the usage counts against the plan\'s limits. Codex sessions report tokens only; Gemini sessions are not listed.\n\n| session | tokens in (incl. cache) | tokens out | API-equivalent USD |\n|---|---:|---:|---:|\n' + '\n'.join(f'| {a} | {b:,} | {"" if c is None else f"{c:,}"} | {"" if d is None else f"{d:.2f}"} |' for a, b, c, d in u))
    L.append('\n## Where things are\n`certified/` corrected code · `REPORT.docx` the short audit report (file, reason and change for each correction) · `original/` submitted code · `CHANGES.diff` · `review/METHOD_BRIEF.md` · `review/findings_*.md` · `review/LEDGER.md` · `review/cert_r*_*.md`')
    open(os.path.join(out, 'CERTIFICATE.md'), 'w').write('\n'.join(L) + '\n'); print(f'{status}: {out}/CERTIFICATE.md ({changed} changed lines, {len(rounds)} certification rounds)')
    _, sub, minor, dec, _ = changes(out); n = len(sub) + len(minor)
    print('\nRESULT   ' + ('Certified' + (', with decisions left to you.' if dec or 'OPEN AUTHOR' in status else '.') if ok else 'NOT certified' + (f' {status[status.index("("):]}' if '(' in status else '') + '.'))
    print('  Changes to the code     ' + (f'{n}' + (f', of which {len(sub)} can alter a result' if sub else ', none of which can alter a result') if n else ('none needed' if not changed else f'{changed} lines (the list of changes could not be read)')))
    if dec: print(f'  Left for you to decide  {len(dec)}')
    print('  Your own files were not modified.')
    print(f'  Open first       {out}/REPORT.docx       the audit report: what was changed and why')
    print(f'  Corrected code   {out}/certified/        each change carries a comment that begins with FIX')
    print(f'  Full record      {out}/CERTIFICATE.md    who checked what, and what was not verified')
    if not ok: print('  What is still open is listed in CERTIFICATE.md. The code in certified/ has NOT passed the final review.')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == 'intake':
        out = a[1]; rest = a[2:]; spec = data = None
        while rest and rest[0] in ('--spec', '--data'):
            if rest[0] == '--spec': spec = rest[1]
            else: data = os.path.abspath(rest[1])
            rest = rest[2:]
        sys.exit(intake(out, spec, data, rest))
    elif a[0] == 'diff': diff(a[1], a[2])
    elif a[0] == 'run': sys.exit(run(a[1], a[2], a[3]))
    elif a[0] == 'outdiff': outdiff(a[1], a[2], a[3], a[4], a[5])
    elif a[0] == 'blind': blind(a[1], a[2])
    elif a[0] == 'precheck': sys.exit(precheck(a[1], a[2]))
    elif a[0] == 'gate': sys.exit(gate(a[1], a[2]))
    elif a[0] == 'verdict': print(last_verdict(a[1]))
    elif a[0] == 'treesha': print(tree_sha(a[1]))
    elif a[0] == 'packet': packet(a[1], a[2], a[3] if len(a) > 3 else '1')
    elif a[0] == 'selftest': selftest(a[1], a[2])
    elif a[0] == 'cardmatch-test': cardmatch_test(*a[1:])
    elif a[0] == 'cardmatch': cardmatch(a[1])
    elif a[0] == 'nocard': nocard(a[1])
    elif a[0] == 'triage': triage(a[1], a[2] if len(a) > 2 else 'auditor', a[3] if len(a) > 3 else None)
    elif a[0] == 'profile': profile(a[1])
    elif a[0] == 'overview': overview(a[1])
    elif a[0] == 'merged': merged(a[1])
    elif a[0] == 'runchecks': runchecks(a[1], a[2], a[3] if len(a) > 3 else '0')
    elif a[0] == 'open': print(open_count(a[2:]))
    elif a[0] == 'finish': finish(a[1], a[2])
    else: print(__doc__); sys.exit(2)
