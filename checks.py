"""Consistency checks that need no generator, plus cut-point and stream bookkeeping.
Run: python checks.py   (NumPy and SciPy)"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'survey_dataset.csv', encoding='utf-8')))
n = len(rows)
col = lambda c: np.array([float(r[c]) for r in rows])
txt = lambda c: np.array([r[c] for r in rows])

print('1. Sample size and missing values')
ids = col('ID')
print(f'   rows = {n}, ID runs 1..{int(ids.max())} consecutively: {bool((ids == np.arange(1, n + 1)).all())}')
print(f'   empty cells in the sheet: {sum(1 for r in rows for v in r.values() if v == "")}')
print('   paper: "The study included 336 undergraduate students ... The final sample of 326 participants";')
print('          "the small amount of missing data (2.5%) was missing completely at random"')

print('\n2. Age: the paper\'s "M age = 21.16, SD = 1.79, range = 18-22" vs the dataset')
age = col('Age')
print(f'   dataset: mean {age.mean():.2f}, SD {age.std(ddof=1):.2f}, min {age.min()}, max {age.max()}')
t = stats.truncnorm((18 - 21.16) / 1.79, (22 - 21.16) / 1.79, loc=21.16, scale=1.79)
print(f'   a normal(21.16, 1.79) truncated to [18, 22] has mean {t.mean():.2f}, SD {t.std():.2f}')
print('   the printed 21.16 and 1.79 are the parameters of the generating recipe (replay.py), not')
print('   statistics of the column. Age values are never below 18 or above 22:',
      bool(((age >= 18) & (age <= 22)).all()))

print('\n3. replay.py\'s truncated-normal draw equals SciPy\'s truncnorm(...).rvs')
rs = np.random.RandomState(999)
a = np.array(['Male'] * 149 + ['Female'] * 177); rs.shuffle(a)
sp = stats.truncnorm((18 - 21.16) / 1.79, (22 - 21.16) / 1.79, loc=21.16, scale=1.79).rvs(n, random_state=rs)
print(f'   max |SciPy - published Age| = {np.abs(sp - age).max():.4f} (rounding to 2 dp allows 0.005); '
      f'rounded SciPy draws equal the column in {int((np.round(sp, 2) == age).sum())} of {n} rows')

print('\n4. Sex')
fem = (txt('Sex') == 'Female').sum()
print(f'   Female {fem} of {n} = {100 * fem / n:.1f}%  (paper: "54.2% female", of a stated 336)')
print(f'   the recipe is a shuffle of exactly {n - fem} Male and {fem} Female')

print('\n5. Cut-points of the choice(p=...) columns (a uniform draw u picks category k when cum[k-1] <= u < cum[k])')
u = np.random.RandomState(999).random_sample(2023)   # the first 2023 doubles of seed 999
spec = {  # name: (start draw, categories in cumulative order, p)
    'Year': (556, ['1', '2', '3', '4'], [.15, .40, .35, .10]),
    'Major': (882, ['Humanities', 'Social Sciences', 'Natural Sciences', 'Engineering', 'Business'], [.2, .25, .2, .2, .15]),
    'Origin': (1371, ['Urban', 'Rural'], [.65, .35]),
    'Pref_Outdoor': (1697, ['1', '2', '3', '4', '5'], [.12, .18, .30, .25, .15]),
}
for c, (s, cats, p) in spec.items():
    uu = u[s:s + n]; v = txt(c); cum = np.cumsum(p)
    gaps = []
    for k in range(len(cats) - 1):
        lo = uu[v == cats[k]].max(); hi = uu[v == cats[k + 1]].min()
        gaps.append(f'({lo:.4f}, {hi:.4f}) ∋ {cum[k]:.2f}' if lo < cum[k] <= hi else f'({lo:.4f}, {hi:.4f}) ✗ {cum[k]:.2f}')
    print(f'   {c} (draws {s}-{s + n - 1}): the column is a monotone step function of u; cut intervals: ' + '; '.join(gaps))
print('   Province is rs.choice(4 labels, 326) = 326 32-bit words (= 163 doubles, draws 1208-1370); Beijing/Guangdong/Sichuan/Shandong = 0/1/2/3.')
words = np.random.RandomState(999).randint(0, 2**32, size=4046, dtype=np.uint32)
code = {'Beijing': 0, 'Guangdong': 1, 'Sichuan': 2, 'Shandong': 3}
print('   Province == low two bits of words 2416-2741 (draws 1208-1370):',
      bool((np.array([code[v] for v in txt('Province')]) == (words[2416:2742] & 3)).all()))

print('\n6. Stream bookkeeping')
rs = np.random.RandomState(999)
tmp = np.array(['Male'] * 149 + ['Female'] * 177); rs.shuffle(tmp)
first_age_draw = rs.random_sample(1)[0]
all_u = np.random.RandomState(999).random_sample(2023)
print(f'   after the shuffle the next double is draw {int(np.where(all_u == first_age_draw)[0][0])} of the seed-999 stream: the shuffle used 460 words = 230 doubles')
print('   draws: Sex 0-229 (shuffle), Age 230-555, Year 556-881, Major 882-1207, Province 1208-1370, Origin 1371-1696, Pref_Outdoor 1697-2022')

print('\n7. Marker variable: paper says "negligible correlations with our main study variables (rs = 0.02 to 0.05)"')
means = {k: col(k) for k in ['Gratitude_mean', 'PR_mean', 'PoM_mean', 'WB_mean']}
pref = col('Pref_Outdoor')
rr = {k: np.corrcoef(pref, v)[0, 1] for k, v in means.items()}
print('   dataset: ' + ', '.join(f'{k} r={v:+.3f}' for k, v in rr.items()))

print('\n8. Table 1 (M (SD), alpha) vs the dataset')
groups = {'Gratitude': ('GRAT', 6, 'Gratitude_mean', '3.82 (0.74)', 0.87), 'Positive Reappraisal': ('PR', 4, 'PR_mean', '4.15 (0.68)', 0.81),
          'Peace of Mind': ('POM', 7, 'PoM_mean', '4.38 (0.59)', 0.89), 'Well-being': ('WB', 18, 'WB_mean', '3.97 (0.71)', 0.86)}
def alpha(X):
    k = X.shape[1]; return k / (k - 1) * (1 - X.var(axis=0, ddof=1).sum() / X.sum(axis=1).var(ddof=1))
for name, (pre, k, mc, tab, al) in groups.items():
    X = np.column_stack([col(f'{pre}{i}') for i in range(1, k + 1)])
    m = X.mean(axis=1)
    print(f'   {name}: Table 1 {tab}, alpha {al}; dataset M {m.mean():.2f} (SD {m.std(ddof=1):.2f}), alpha {alpha(X):.2f}')
print('   the four *_mean columns equal the row means of their items (3 dp): ' +
      str({mc: bool(np.allclose(col(mc), np.round(np.column_stack([col(f"{pre}{i}") for i in range(1, k + 1)]).mean(axis=1), 3), atol=1.5e-3))
           for _, (pre, k, mc, _, _) in groups.items()}))

print('\n9. Table 2 correlations vs the dataset (*_mean columns)')
names = list(means)
paper = {(1, 0): .52, (2, 0): .48, (2, 1): .45, (3, 0): .56, (3, 1): .42, (3, 2): .51}
for (i, j), v in paper.items():
    print(f'   {names[j]} - {names[i]}: Table 2 {v:.2f}, dataset {np.corrcoef(means[names[i]], means[names[j]])[0, 1]:.2f}')

print('\n10. Item columns (GRAT, PR, POM, WB): is any column a window of the generator\'s continuing stream?')
rs = np.random.RandomState(999); rs.random_sample(2023)
z = rs.normal(size=20000)
for k, v in means.items():
    y = (v - v.mean()) / v.std()
    best = max(abs(((z[o:o + n] - z[o:o + n].mean()) @ y) / (n * z[o:o + n].std())) for o in range(0, len(z) - n, 3))
    print(f'   {k}: best |r| with any window of 20000 normal draws after draw 2023 = {best:.2f} (chance level for ~6,600 windows is about 0.23)')
print('   see screen/ for the rngdetect screen of the item columns.')
