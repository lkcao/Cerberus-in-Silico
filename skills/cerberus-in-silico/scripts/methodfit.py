#!/usr/bin/env python3
"""Method fit (Cerberus in Silico): is the chosen statistical method suitable for the data and the research question?
An advisory assessment by one model session (reviewer M), run alongside the audit. It judges the choice of method, not
its implementation; it changes no code and has no bearing on certification. The steps below use no tokens.

  shape  <out>   review/DATA_SHAPE.md: the distribution of every column of the input data (kind of variable, zeros,
                 variance relative to the mean, skewness, mass at the bounds, rare categories). Facts only.
  basis  <out>   exit 0 when there is a basis for an assessment (input data, a paper or description, or both);
                 exit 1 when only code was submitted, in which case the method fit is not assessed.
  packet <out>   review/packet_methodfit.md: the instructions (prompts/METHOD_FIT.md) and all the material, in one file.
  check  <out>   exit 0 when review/METHOD_FIT.md is complete (a score 0-10 and an assessment; violations and
                 alternatives when the score is 5 or less); otherwise prints what is missing and exits 1.
  docx   <out>   METHOD_FIT.docx (one page) and a short section at the end of CERTIFICATE.md.
"""
import os, re, sys, json

THRESHOLD = 5          # a score at or below this means "clearly unsuitable": violations and alternatives are reported
MAXWORDS = 300         # assessment, violations and alternatives together: what fits on one page
MAXFILES, MAXCOLS = 12, 60
HERE = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(HERE)
CODE_EXT = ('.py', '.ipynb', '.r', '.rmd', '.qmd', '.do', '.ado', '.sps', '.sas')

def rv(out, *p): return os.path.join(out, 'review', *p)
def read(p):
    try: return open(p, errors='ignore').read()
    except OSError: return ''

# ---------- shape: distribution facts about every column
def g(v): return f'{v:.3g}' if isinstance(v, float) else str(v)

def describe(s, key):
    """(kind, non-missing, distinct, distribution) for one column, or None when it is empty."""
    import pandas as pd
    v = s.dropna(); m = len(v)
    if m == 0: return None
    nun = int(v.nunique())
    if key.search(str(s.name)): return ('identifier', m, nun, 'unique per row' if nun == m else f'repeats: up to {int(v.value_counts().iloc[0])} rows per value')
    if pd.api.types.is_bool_dtype(v): v = v.astype(int)
    elif not pd.api.types.is_numeric_dtype(v):
        vc = v.astype(str).value_counts(); rare = int((vc / m < .05).sum())
        return ('categorical', m, nun, f'most frequent "{str(vc.index[0])[:20]}" {100 * vc.iloc[0] / m:.0f}%'
                + (f'; {rare} categories under 5%' if rare and nun <= 50 else '') + ('; many distinct values (text or identifier)' if nun > 50 else ''))
    v = v.astype(float); mean, var = v.mean(), v.var(); lo, hi = v.min(), v.max()
    if nun == 2:
        p = float((v == hi).mean())
        return ('binary', m, nun, f'{g(hi)} in {100 * p:.1f}% ({int((v == hi).sum())} rows)' + ('; rare outcome category' if min(p, 1 - p) < .1 else ''))
    integer = bool((v == v.round()).all())
    kind = ('count or ordinal' if nun <= 10 else 'count') if integer and lo >= 0 else 'integer' if integer else 'proportion' if lo >= 0 and hi <= 1 else 'continuous'
    z = float((v == 0).mean()); notes = [f'range {g(lo)} to {g(hi)}, mean {g(mean)}, sd {g(var ** .5)}']
    if z >= .05: notes.append(f'zeros {100 * z:.1f}%')
    if kind.startswith('count') and mean > 0: notes.append(f'variance/mean {var / mean:.2f}')
    sk = float(v.skew()) if m > 2 else 0.0
    if abs(sk) >= 1: notes.append(f'skewness {sk:.1f}')
    for name, b in (('minimum', lo), ('maximum', hi)):
        share = float((v == b).mean())
        if share >= .15 and not (name == 'minimum' and b == 0 and z >= .05): notes.append(f'{100 * share:.0f}% at the {name} ({g(b)})')
    return (kind, m, nun, '; '.join(notes))

def shape(out):
    sys.path.insert(0, HERE)
    try: import dataprofile as dp            # the same file types, reader and size limit as the data profile
    except BaseException as e: open(rv(out, 'DATA_SHAPE.md'), 'w').write(f'# Data shape\n\nNot described: {e}\n'); print('data shape: not done'); return
    info = json.load(open(rv(out, 'intake.json'))); files = []
    for d in [d for d in dict.fromkeys([info.get('data'), info.get('srcdir')]) if d]:
        for a, dn, fs in os.walk(d):
            dn[:] = [x for x in dn if not x.startswith('.') and not x.endswith('_certified') and x not in ('review', 'work', 'original', 'certified')]
            files += [os.path.join(a, x) for x in sorted(fs) if os.path.splitext(x)[1].lower() in dp.EXT]
    files = list(dict.fromkeys(files))
    if not files: open(rv(out, 'DATA_SHAPE.md'), 'w').write('# Data shape\n\nNo tabular data file was found next to the code or in the data folder.\n'); print('data shape: no data'); return
    L = ['# Data shape (made by a script; distributions of the input columns, for judging whether a method suits the data)\n',
         'Kinds: identifier (by its name), binary (two values), count (non-negative integers), count or ordinal (non-negative integers, at most 10 values), '
         'integer, proportion (within 0 to 1), continuous, categorical. A variance/mean ratio above 1 for a count means overdispersion relative to Poisson. '
         'The columns describe the raw files, before the filters of the code.\n']
    for p in files[:MAXFILES]:
        rel = os.path.basename(p)
        if os.path.getsize(p) > dp.MAXMB * 1e6: L.append(f'### `{rel}`: not described (larger than CERT_PROFILE_MB)\n'); continue
        try: d = dp.load(p)
        except Exception as e: L.append(f'### `{rel}`: could not be read ({type(e).__name__})\n'); continue
        L += [f'### `{rel}`: {len(d):,} rows', '| column | kind | non-missing | distinct | distribution |', '|---|---|---:|---:|---|']
        for c in list(d.columns)[:MAXCOLS]:
            try: r = describe(d[c], dp.KEY)
            except Exception: r = None
            if r: L.append(f'| `{c}` | {r[0]} | {r[1]:,} | {r[2]:,} | {r[3]} |')
        L.append(f'(only the first {MAXCOLS} columns are described)\n' if d.shape[1] > MAXCOLS else '')
    if len(files) > MAXFILES: L.append(f'({len(files) - MAXFILES} further file(s) not described)')
    open(rv(out, 'DATA_SHAPE.md'), 'w').write('\n'.join(L) + '\n'); print(f'data shape: {min(len(files), MAXFILES)} file(s) described')

# ---------- basis: data, a paper, or both
def basis(out):
    """(data, paper): whether input data and an author's description of the study were submitted."""
    data = '| column |' in read(rv(out, 'DATA_SHAPE.md')) or re.search(r'^- `[^`]+` — exists', read(os.path.join(out, 'INTAKE.md')), re.M) is not None
    return data, bool(read(os.path.join(out, 'SPEC.md')).strip())

# ---------- packet: instructions and material in one file
def packet(out):
    def f(p, title):
        t = read(p); return f'\n\n===== {title} =====\n{t}' if t.strip() else ''
    code = ''
    for a, _, fs in os.walk(os.path.join(out, 'original')):
        for x in sorted(fs):
            if os.path.splitext(x)[1].lower() in CODE_EXT:
                p = os.path.join(a, x)
                code += f'\n\n===== {os.path.relpath(p, out)}  (line numbers added) =====\n```\n' + '\n'.join(f'{i:>5}  {l}' for i, l in enumerate(read(p).split('\n'), 1)) + '\n```'
    if len(code) > 250_000: code = '\n\n===== code =====\nToo large to include: read the files under `original/`.'
    body = ('# Packet for reviewer M (method fit)\n\nEverything you need is in this file: your instructions first, then the material. Do not re-open the files reproduced here.'
            + f(os.path.join(SK, 'prompts', 'METHOD_FIT.md'), 'INSTRUCTIONS: METHOD_FIT.md') + f(os.path.join(out, 'SPEC.md'), 'SPEC.md') + f(os.path.join(out, 'INTAKE.md'), 'INTAKE.md')
            + f(rv(out, 'DATA_SHAPE.md'), 'review/DATA_SHAPE.md') + f(rv(out, 'DATA_PROFILE.md'), 'review/DATA_PROFILE.md') + f(rv(out, 'METHOD_BRIEF.md'), 'review/METHOD_BRIEF.md') + code)
    os.makedirs(rv(out, 'fit'), exist_ok=True); open(rv(out, 'packet_methodfit.md'), 'w').write(body.replace('<SKILL>', SK) + '\n')

# ---------- the reviewer's output
def parse(out):
    t = read(rv(out, 'METHOD_FIT.md'))
    if not t.strip(): return None
    one = lambda k: (re.findall(rf'^\**{k}\**\s*:\**\s*(.+)$', t, re.M | re.I) or [''])[0].strip()
    sc = re.match(r'(\d+(?:\.\d+)?)', one('Score')); score = round(float(sc.group(1))) if sc and float(sc.group(1)) <= 10 else None
    def items(h):
        m = re.search(rf'^##\s*{h}\s*\n(.*?)(?=^##\s|^Unverified:|\Z)', t, re.M | re.S | re.I)
        return [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'^\s*[-*]\s+', m.group(1), flags=re.M)[1:] if x.strip()] if m else []
    a = re.search(r'^\**Assessment\**\s*:\**\s*(.+?)(?=\n\s*\n|\n##|\nUnverified:|\Z)', t, re.M | re.S | re.I)
    return dict(analysis=one('Analysis'), data=one('Data examined'), score=score, assessment=re.sub(r'\s+', ' ', a.group(1)).strip() if a else '',
                violations=items('Violations'), alternatives=items('Alternatives'))

def problems(r):
    if r is None: return ['review/METHOD_FIT.md is missing or empty']
    miss, n = [], len(r['assessment'].split())
    if r['score'] is None: miss.append('a line "Score: <integer 0-10>"')
    if n < 20: miss.append('a line "Assessment: <one paragraph of 60 to 100 words>"')
    if n > 110: miss.append(f'a shorter assessment ({n} words; at most 100)')
    if r['score'] is not None and r['score'] <= THRESHOLD:
        if not r['violations']: miss.append(f'a "## Violations" section with at least one item (the score is {THRESHOLD} or less)')
        if not r['alternatives']: miss.append(f'a "## Alternatives" section with at least one item (the score is {THRESHOLD} or less)')
        w = sum(len(x.split()) for x in [r['assessment']] + r['violations'][:3] + r['alternatives'][:3])
        if w > MAXWORDS: miss.append(f'shorter text: the assessment, violations and alternatives have {w} words together; at most {MAXWORDS} fit on one page')
    return miss

def check(out):
    r = parse(out); miss = problems(r)
    if miss: print('missing: ' + '; '.join(miss)); return 1
    print(f'method fit: {r["score"]}/10'); return 0

# ---------- the one-page document
NOT_ASSESSED = ('The suitability of the statistical method could not be assessed. An assessment of method fit compares the assumptions '
                'of the method with two sources of evidence: the empirical structure of the data (the distribution and range of the outcome, '
                'the share of zeros, overdispersion, and dependence among observations) and the estimand implied by the research question. '
                'Only the analysis code was submitted, without the input data or a description of the study (a manuscript, a methods section '
                'or a pre-analysis plan), so neither source is available. An assessment from the code alone would rest on assumptions about '
                'the data and the question that cannot be verified, and none is given. To obtain one, place the input data, the manuscript, '
                'or both in the folder with the code and run the review again.')
INCOMPLETE = ('The suitability of the statistical method could not be assessed in this run: the session that assesses method fit did not '
              'deliver a complete assessment. This is a failure of the run, not a judgement on the method. Running the review again on the '
              'same folder repeats the assessment; the session logs are in review/logs/.')

def docx(out):
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.oxml.ns import qn
    r = parse(out); has_data, has_paper = basis(out)
    state = 'no basis' if not (has_data or has_paper) else 'assessed' if not problems(r) else 'incomplete'
    # plain document: Times New Roman 12 pt, black, line spacing 1.5; bold only for the title, the score and the section headings
    d = Document(); st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(12); st.font.color.rgb = RGBColor(0, 0, 0)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman'); st.paragraph_format.line_spacing = 1.5
    for s_ in d.sections: s_.left_margin = s_.right_margin = Cm(2.5); s_.top_margin = s_.bottom_margin = Cm(1.8)
    def para(text, after=4, bold=False, before=0, style=None):
        p = d.add_paragraph(style=style); x = p.add_run(re.sub(r'\*\*(.+?)\*\*', r'\1', text.replace('`', ''))); x.bold = bold
        x.font.name = 'Times New Roman'; x.font.size = Pt(12); x.font.color.rgb = RGBColor(0, 0, 0)
        p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before); return p
    para('Method fit', after=0, bold=True)
    if state == 'assessed':
        bad = r['score'] <= THRESHOLD
        verdict = ('unsuitable' if r['score'] <= 2 else 'clearly unsuitable' if bad else 'acceptable, debatable' if r['score'] == 6
                   else 'suitable, minor concerns' if r['score'] <= 8 else 'suitable')
        para('Analysis: ' + r['analysis'][:220], after=2)
        para(f'Score: {r["score"]} / 10 ({verdict})', bold=True)
        if bad: para('1. Assessment', after=0, bold=True, before=4)
        para(r['assessment'])
        if bad:
            para('2. Violations of model assumptions', after=0, bold=True, before=4)
            for v in r['violations'][:3]: para(v, after=2, style='List Bullet')
            para('3. Recommended alternative methods and models', after=0, bold=True, before=4)
            for a in r['alternatives'][:3]: para(a, after=2, style='List Bullet')
        basis_txt = ' and '.join(x for x, y in (('the input data', r['data'].lower().startswith('yes')), ('the description of the study', has_paper)) if y) or 'the code'
        para(f'Basis: {basis_txt}, the principle cards of the method, and the code. The assessment concerns the choice of method, not its implementation: '
             'errors in the code are corrected by the audit and reported in REPORT.docx. It is advisory, changes no code and has no bearing on certification. '
             'Record: review/METHOD_FIT.md.', after=0, before=6)
        line = (f'Score {r["score"]}/10 for {r["analysis"].rstrip(". ") or "the headline analysis"}. '
                + (f'Clearly unsuitable (score {THRESHOLD} or less): {len(r["violations"])} assumption violation(s) and {len(r["alternatives"])} alternative(s) are given in `METHOD_FIT.docx`.'
                   if bad else 'Suitable or acceptable; see `METHOD_FIT.docx`.') + ' Record: `review/METHOD_FIT.md`.')
        msg = f'method fit: {r["score"]}/10'
    else:
        para('Score: not assessed', bold=True, before=4)
        para(NOT_ASSESSED if state == 'no basis' else INCOMPLETE)
        para('No score is given. The absence of an assessment is not a judgement on the method.' if state == 'no basis'
             else 'No score is given.', after=0, before=6)
        line = ('Not assessed: only code was submitted, without input data or a description of the study.' if state == 'no basis'
                else 'Not assessed: the method-fit session did not deliver a complete assessment (see `review/logs/`).')
        msg = 'method fit: not assessed (' + ('no data and no paper' if state == 'no basis' else 'incomplete output') + ')'
    d.save(os.path.join(out, 'METHOD_FIT.docx'))
    cert = os.path.join(out, 'CERTIFICATE.md')
    if os.path.exists(cert) and '## Method fit' not in read(cert):
        open(cert, 'a').write('\n## Method fit (advisory; no bearing on certification)\n' + line + '\n')
    print(f'{msg} -> {os.path.join(out, "METHOD_FIT.docx")}')

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) != 2 or a[0] not in ('shape', 'basis', 'packet', 'check', 'docx'): print(__doc__); sys.exit(2)
    if a[0] == 'basis': b = basis(a[1]); print(f'data: {"yes" if b[0] else "no"}; paper: {"yes" if b[1] else "no"}'); sys.exit(0 if any(b) else 1)
    sys.exit({'shape': shape, 'packet': packet, 'check': check, 'docx': docx}[a[0]](a[1]) or 0)
