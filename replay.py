"""Regenerate the demographic columns of the BMC Psychology 2025 survey dataset with NumPy.

One stream: np.random.seed(999), then the seven columns drawn in this order for n = 326 rows
(Sex, Age, Year, Major, Province, Origin, Pref_Outdoor).  Compares every cell with
survey_dataset.csv, writes compare.csv and exits non-zero on any mismatch.
Needs only NumPy and the standard library (no SciPy, no rngdetect).
"""
import csv
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np

HERE = Path(__file__).resolve().parent
N = 326
SEED = 999

# --- the recipe ----------------------------------------------------------------------
np.random.seed(SEED)
sex = np.array(['Male'] * 149 + ['Female'] * 177)
np.random.shuffle(sex)                                   # 149 men, 177 women, shuffled in place

# Age: a normal(21.16, 1.79) truncated to [18, 22], one uniform draw per row, rounded to 2 dp.
# (SciPy's truncnorm(a, b, loc, scale).rvs(n) takes the same draws; written out here with NumPy.)
LOC, SCALE, LO, HI = 21.16, 1.79, 18.0, 22.0
nd = NormalDist()
cdf_lo, cdf_hi = nd.cdf((LO - LOC) / SCALE), nd.cdf((HI - LOC) / SCALE)
u_age = np.random.random_sample(N)
age_exact = np.array([LOC + SCALE * nd.inv_cdf(cdf_lo + u * (cdf_hi - cdf_lo)) for u in u_age])
age = np.round(age_exact, 2)

year = np.random.choice([1, 2, 3, 4], size=N, p=[0.15, 0.40, 0.35, 0.10])
major = np.random.choice(['Humanities', 'Social Sciences', 'Natural Sciences', 'Engineering', 'Business'],
                         size=N, p=[0.20, 0.25, 0.20, 0.20, 0.15])
province = np.random.choice(['Beijing', 'Guangdong', 'Sichuan', 'Shandong'], size=N)   # equal probabilities
origin = np.random.choice(['Urban', 'Rural'], size=N, p=[0.65, 0.35])
pref = np.random.choice([1, 2, 3, 4, 5], size=N, p=[0.12, 0.18, 0.30, 0.25, 0.15])

GEN = {'Age': age_exact, 'Sex': sex, 'Year': year, 'Major': major, 'Province': province,
       'Origin': origin, 'Pref_Outdoor': pref}
ORDER = ['Sex', 'Age', 'Year', 'Major', 'Province', 'Origin', 'Pref_Outdoor']   # draw order
SHOW = ['Age', 'Sex', 'Year', 'Major', 'Province', 'Origin', 'Pref_Outdoor']   # sheet order
TEXT = {'Sex', 'Major', 'Province', 'Origin'}

# --- compare ---------------------------------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'survey_dataset.csv', encoding='utf-8')))
assert len(rows) == N
out = []
ok = {c: 0 for c in SHOW}
for i, r in enumerate(rows):
    rec = {'ID': r['ID']}
    for c in SHOW:
        g, p = GEN[c][i], r[c]
        if c in TEXT:
            rec[f'{c}_published'], rec[f'{c}_generated'], rec[f'{c}_diff'] = p, str(g), ''
            hit = (p == str(g))
        elif c == 'Age':
            d = float(p) - float(g)
            rec[f'{c}_published'], rec[f'{c}_generated'], rec[f'{c}_diff'] = p, repr(float(g)), f'{d:.2e}'
            hit = (float(p) == round(float(g), 2))      # printed to 2 decimals
        else:
            d = int(p) - int(g)
            rec[f'{c}_published'], rec[f'{c}_generated'], rec[f'{c}_diff'] = p, str(int(g)), '0' if d == 0 else f'{d:.2e}'
            hit = (d == 0)
        ok[c] += hit
    out.append(rec)
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in SHOW:
    print(f'{c}: {ok[c]} of {N} cells reproduced')
tot = sum(ok.values())
print(f'\n{tot} of {N * len(SHOW)} cells reproduced (7 columns x {N} rows).')
sys.exit(0 if tot == N * len(SHOW) else 1)
