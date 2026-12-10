# Stand-in for an AI agent, used by "selftest.sh check". It calls no model and uses no subscription: it reads the prompt
# of each session and writes a fixed, minimal answer (one finding, one correction, one PASS, one method-fit score), so that every step of the
# pipeline can be exercised on a computer in about a minute. It says nothing about what real reviewers find.
import sys, os, re, json
a = sys.argv[1:]
if a[:1] == ['auth']: print('{"loggedIn": true, "authMethod": "claude.ai"}'); sys.exit(0)
if a[:1] == ['--version']: print('stub 0'); sys.exit(0)
p = a[a.index('-p') + 1]; rv = re.search(r'Run folder \(your working directory\): (.+?) \. Skill folder', p).group(1) + '/review'
tail = 'Checks:\n' + ''.join(f'| {i} | n.a. |\n' for i in range(1, 17)) + '\nCoverage: all\nExecuted: yes\nUnverified: none\n\n'
chk = '''import subprocess, sys, re
out = subprocess.run([sys.executable, "analysis.py"], capture_output=True, text=True).stdout
m = re.search(r"Mean age by arm:\\n.*\\n0\\s+([\\d.]+)", out)
v = float(m.group(1)) if m else -1
print(("DEFECT PRESENT" if v > 90 else "DEFECT ABSENT") + f": mean age in arm 0 printed as {v}")
'''
m = re.search(r'You are auditor ([XC]).*?Your folder: (.+?) \. ', p, re.S)
if m:
    w, d = m.groups()
    open(d + '/scratch/saw.txt', 'w').write('packet ok\n' if os.path.exists(d + '/packet.md') else 'NO PACKET\n')
    open(f'{d}/checks/{w}1.py', 'w').write(chk)
    extra = '' if w == 'X' else '### C2 [should-fix] analysis.py:30\nClaim: t test on duplicated rows.\nEvidence: lines 20 and 30.\nImpact: p value.\nCheck: none (read off two lines)\n\nMethods:\n| card | principle | status |\n|---|---|---|\n\nMethods without a card: none\n\n'
    open(d + '/findings.md', 'w').write(f'# Findings {w}\n\n### {w}1 [blocking] analysis.py:{24 if w == "X" else 23}-24\nClaim: age 999 treated as data.\nEvidence: checks/{w}1.py\nImpact: mean age.\nCheck: checks/{w}1.py\n\n' + extra + tail + 'Verdict: FAIL\n')
elif 'packet_fixer_r' in p:
    f = os.path.dirname(rv) + '/work/analysis.py'; s = open(f).read()
    if 'FIX X1' not in s: s = s.replace('visits = pd.read_csv("visits.csv")', 'visits = pd.read_csv("visits.csv")\npatients["age"] = patients["age"].replace(999, np.nan)  # FIX X1 C1: 999 is a code for missing age'); open(f, 'w').write(s)
    open(rv + '/LEDGER.md', 'w').write('# Ledger\n\n## Round 1\n| findings | decision | where | evidence |\n|---|---|---|---|\n| X1, C1 | fixed | analysis.py:18 | checks/X1.py |\n| C2 | author decision | analysis.py:30 | - |\n\n## Author decisions\nC2: aggregate visits or not.\n\nRound 1 done\n')
    json.dump([dict(file='analysis.py', lines='18', problem='999 as age', change='recode to missing', effect='mean age falls')], open(rv + '/CHANGES.json', 'w'))
elif 'You are certifier' in p:
    w, k = re.search(r'You are certifier ([XC])', p).group(1), re.search(r'certification round (\d+)', p).group(1)
    open(f'{rv}/cert_r{k}_{w}.md', 'w').write(f'# Certifier {w}\n\n| row | verdict |\n|---|---|\n| X1, C1 | closed |\n\nCoverage: all\nExecuted: yes\nUnverified: none\n\nVerdict: PASS\n')
elif 'You are reviewer M' in p:
    open(rv + '/METHOD_FIT.md', 'w').write('# Method fit\nAnalysis: logistic regression of recovered (analysis.py:42-48)\nQuestion: which biomarkers predict recovery (source: SPEC)\nData examined: yes\nScore: 8\n'
        'Assessment: ' + 'The outcome is binary and balanced, and logistic regression is a standard model for a binary outcome in a sample of this size. ' * 2 + '\n\nUnverified: none\n')
else: sys.exit(1)
print(json.dumps(dict(result='ok', usage=dict(input_tokens=1, output_tokens=1), total_cost_usd=0)))
