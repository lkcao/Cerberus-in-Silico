#!/usr/bin/env python3
"""Profile of the input data files, for the reviewers (Cerberus in Silico, stage 0b; no tokens).
usage: dataprofile.py <dir> [<dir> ...]   -> markdown on stdout
Reports only what a reviewer of analysis code needs and cannot see in the code: rows and columns, which identifier
columns repeat, which columns have missing values, numeric columns whose extreme value looks like a missing-value code
(999, -9 ...), text columns that hold numbers, and for columns shared by two files whether each side is unique
(what a merge on that column will do to the row count). Facts only; whether any of it is a defect is the reviewer's call."""
import os, sys, re
try: import pandas as pd
except Exception as e: print(f'Data profile not done: pandas is not available to the Python that runs the scripts of the pipeline (run setup.sh deps) ({e}).'); sys.exit(0)
EXT = {'.csv', '.tsv', '.tab', '.dta', '.parquet', '.xlsx', '.xls', '.feather', '.sav'}
MAXMB = float(os.environ.get('CERT_PROFILE_MB', '200')); MAXFILES = 12; MAXCOLS = 80
SENT = {9, 99, 999, 9999, 99999, 98, 998, 9998, 97, 997, 88, 888, 8888, 77, 777, -1, -7, -8, -9, -77, -88, -99, -999, -9999}
KEY = re.compile(r'(^|_)(id|ids|key|code|fips|uid|pid|no|num|number)$|^id|_id_|identifier', re.I)

def load(f):
    e = os.path.splitext(f)[1].lower()
    if e == '.csv': return pd.read_csv(f, low_memory=False)
    if e in ('.tsv', '.tab'): return pd.read_csv(f, sep='\t', low_memory=False)
    if e == '.dta': return pd.read_stata(f, convert_categoricals=False)
    if e == '.parquet': return pd.read_parquet(f)
    if e in ('.xlsx', '.xls'): return pd.read_excel(f)
    if e == '.feather': return pd.read_feather(f)
    if e == '.sav': return pd.read_spss(f, convert_categoricals=False)

def fmt(v): return f'{v:g}' if isinstance(v, float) else str(v)

def profile(path, rel):
    d = load(path); n = len(d); L = [f'### `{rel}`: {n:,} rows × {d.shape[1]} columns']
    if n == 0: return L + ['- empty'], {}
    keys = {}
    full = int(d.duplicated().sum())
    if full: L.append(f'- {full:,} rows are exact copies of another row')
    for c in list(d.columns)[:MAXCOLS]:
        s = d[c]; miss = int(s.isna().sum()); notes = []
        nun = s.nunique(dropna=True)
        if KEY.search(str(c)) or c == d.columns[0] and nun > 0.5 * n:
            keys[str(c)] = (nun == n - miss, nun)
            if nun < n - miss: notes.append(f'identifier that repeats: {nun:,} distinct values in {n - miss:,} rows (up to {int(s.value_counts().iloc[0])} rows per value)')
        if miss: notes.append(f'{miss:,} missing ({100 * miss / n:.1f}%)')
        if pd.api.types.is_numeric_dtype(s) and nun > 5:
            v = s.dropna(); q1, q3 = v.quantile(.25), v.quantile(.75); iqr = (q3 - q1) or (v.std() or 1)
            for ext in (v.max(), v.min()):
                if float(ext) in SENT and float(ext).is_integer():
                    rest = v[v != ext]
                    if len(rest) and abs(ext - (rest.max() if ext == v.max() else rest.min())) > 3 * iqr:
                        notes.append(f'value {fmt(ext)} in {int((v == ext).sum()):,} rows, far from the other values ({fmt(rest.min())} to {fmt(rest.max())}): possibly a code for missing')
        elif s.dtype == object and nun > 5:
            num = pd.to_numeric(s, errors='coerce'); ok = int(num.notna().sum())
            if ok > 0.8 * (n - miss) and ok < n - miss:
                odd = s[num.isna() & s.notna()].astype(str).value_counts().head(4)
                notes.append('text column that is mostly numbers; non-numeric entries: ' + ', '.join(f'"{k}" ×{v}' for k, v in odd.items()))
        if nun <= 1 and n > 1: notes.append('constant')
        if notes: L.append(f'- `{c}`: ' + '; '.join(notes))
    if d.shape[1] > MAXCOLS: L.append(f'- (only the first {MAXCOLS} columns were examined)')
    if len(L) == 1: L.append('- nothing to report: no repeated identifier, no missing value, no suspicious code')
    return L, keys

def main(dirs):
    files = []
    for d in dict.fromkeys(dirs):
        for a, dn, fs in os.walk(d):
            dn[:] = [x for x in dn if not x.startswith('.') and x not in ('review', 'work', 'original', 'certified')]
            files += [(os.path.join(a, x), os.path.relpath(os.path.join(a, x), d).replace(os.sep, '/')) for x in sorted(fs) if os.path.splitext(x)[1].lower() in EXT]
    seen = set(); files = [f for f in files if not (f[1] in seen or seen.add(f[1]))]
    if not files: print('No tabular data file found next to the code or in the data folder.'); return
    out = ['# Input data profile (made by a script before any review; facts about the files, not judgements)\n']; allkeys = {}
    for p, rel in files[:MAXFILES]:
        if os.path.getsize(p) > MAXMB * 1e6: out.append(f'### `{rel}`: not profiled ({os.path.getsize(p) / 1e6:.0f} MB, above CERT_PROFILE_MB)'); continue
        try: L, k = profile(p, rel); out += L; allkeys[rel] = k
        except Exception as e: out.append(f'### `{rel}`: could not be read ({type(e).__name__}: {str(e)[:120]})')
    if len(files) > MAXFILES: out.append(f'\n({len(files) - MAXFILES} further file(s) not profiled)')
    shared = {}
    for rel, k in allkeys.items():
        for c, (uniq, nun) in k.items(): shared.setdefault(c, []).append((rel, uniq))
    rows = [f'- `{c}`: ' + '; '.join(f'{"unique" if u else "REPEATS"} in `{r}`' for r, u in v) + ('. A merge on it multiplies rows unless the repeating side is aggregated first.' if sum(not u for _, u in v) >= 1 and len(v) > 1 else '')
            for c, v in shared.items() if len(v) > 1]
    if rows: out += ['\n### Columns shared by two or more files (possible merge keys)'] + rows
    print('\n'.join(out))

if __name__ == '__main__': main(sys.argv[1:])
