# Reproducing data in "Examining a structural equation model of peace of mind, gratitude, and positive reappraisal in predicting psychological well-being among college students" with a random number generator

**Summary**

- Seven demographic columns of the paper's supplementary survey dataset (Age, Sex, Year, Major, Province, Origin and the marker variable Pref_Outdoor) are reproduced exactly: **2,282 of 2,282 cells** (7 columns × 326 students).
- One recipe produces all seven: NumPy's legacy generator with `np.random.seed(999)`, then a `shuffle`, a truncated normal and five `choice` calls, drawn in the order Sex, Age, Year, Major, Province, Origin, Pref_Outdoor from one stream (draws 0 to 2,022).
- The paper presents the dataset as collected data: "Data were collected online between late October and mid-November 2023 using the Wjx platform". It does not say any column was simulated.
- The recipe's Age parameters `21.16` and `1.79` are the paper's printed "M age = 21.16, SD = 1.79" but the column's own mean and SD are 20.27 and 1.03. Table 1 and Table 2 values also differ from the dataset's scale scores.
- The 26 questionnaire item columns (and their four mean columns) are **not** reproduced.

## Paper

Du W., Liu L. "Examining a structural equation model of peace of mind, gratitude, and positive
reappraisal in predicting psychological well-being among college students." *BMC Psychology*
2025; 13: 1088. [doi:10.1186/s40359-025-03445-x](https://doi.org/10.1186/s40359-025-03445-x) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12482322).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`survey_dataset.csv` is the whole of Additional file 1 (`40359_2025_3445_MOESM1_ESM.xlsx`, Sheet1:
326 rows × 47 columns), transcribed with the sheet's own column names. The Data availability
statement says: "The raw, anonymized dataset generated and analyzed for this study is included as
a supplementary information file with this article."

Methods, Participants and procedures: "The final sample of 326 participants exceeded the minimum
required threshold for reliable estimation." "Data were collected online between late October and
mid-November 2023 using the Wjx platform, a secure survey tool." The sampled students are said to
be "from four universities located in four provinces of mainland China: Beijing, Guangdong,
Sichuan, and Shandong". The study "included 336 undergraduate students (54.2% female; M age =
21.16, SD = 1.79, range = 18–22)". The marker variable is described in the common-method-bias
checks: "a theoretically unrelated marker variable (“preference for outdoor activities”) showed
negligible correlations with our main study variables (rs = 0.02 to 0.05)".

## Finding

```python
import numpy as np
from scipy import stats
n = 326
np.random.seed(999)
sex = np.array(['Male'] * 149 + ['Female'] * 177);  np.random.shuffle(sex)
age = np.round(stats.truncnorm((18 - 21.16) / 1.79, (22 - 21.16) / 1.79, loc=21.16, scale=1.79).rvs(n), 2)
year = np.random.choice([1, 2, 3, 4], n, p=[.15, .40, .35, .10])
major = np.random.choice(['Humanities', 'Social Sciences', 'Natural Sciences', 'Engineering', 'Business'], n, p=[.2, .25, .2, .2, .15])
province = np.random.choice(['Beijing', 'Guangdong', 'Sichuan', 'Shandong'], n)
origin = np.random.choice(['Urban', 'Rural'], n, p=[.65, .35])
pref_outdoor = np.random.choice([1, 2, 3, 4, 5], n, p=[.12, .18, .30, .25, .15])
```

- **Distributions.** Age is a normal(21.16, 1.79) truncated to [18, 22] and rounded to 2 decimals.
  Sex is an exact 149 / 177 split in random order. Year, Major, Origin and Pref_Outdoor are
  categorical draws with round probabilities (for example Pref_Outdoor 12 / 18 / 30 / 25 / 15 %);
  Province is four equally likely labels.
- **Order.** The columns are consecutive blocks of one stream: Sex 0–229, Age 230–555, Year
  556–881, Major 882–1,207, Province 1,208–1,370, Origin 1,371–1,696, Pref_Outdoor 1,697–2,022
  (see Technical notes). The ordering is not the sheet's column order.
- **All rows.** Every one of the 326 rows reproduces, including the 15 Pref_Outdoor cells that
  an earlier affine-map replay set aside.
- **Derived columns.** None of the seven depends on another. The four `*_mean` columns are row
  means of the item columns (checked in `checks.py`); the items are not reproduced.
- The paper does not say that any of these columns was simulated.

Run `python replay.py` (NumPy and the standard library). It regenerates every cell, writes
`compare.csv` and exits non-zero on any mismatch. Its last line:

    2282 of 2282 cells reproduced (7 columns x 326 rows).

### Published vs generated (first and last rows; `compare.csv` has all 326)

<table>
<tr><th rowspan="2">ID</th><th colspan="2">Age</th><th colspan="2">Sex</th><th colspan="2">Year</th><th colspan="2">Major</th><th colspan="2">Province</th><th colspan="2">Origin</th><th colspan="2">Pref_Outdoor</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>1</td><td>20</td><td>20.00</td><td>Female</td><td>Female</td><td>3</td><td>3</td><td>Natural Sciences</td><td>Natural Sciences</td><td>Sichuan</td><td>Sichuan</td><td>Urban</td><td>Urban</td><td>3</td><td>3</td></tr>
<tr><td>2</td><td>19.92</td><td>19.92</td><td>Male</td><td>Male</td><td>1</td><td>1</td><td>Humanities</td><td>Humanities</td><td>Shandong</td><td>Shandong</td><td>Urban</td><td>Urban</td><td>4</td><td>4</td></tr>
<tr><td>3</td><td>21.48</td><td>21.48</td><td>Female</td><td>Female</td><td>3</td><td>3</td><td>Social Sciences</td><td>Social Sciences</td><td>Beijing</td><td>Beijing</td><td>Rural</td><td>Rural</td><td>3</td><td>3</td></tr>
<tr><td>324</td><td>21.24</td><td>21.24</td><td>Female</td><td>Female</td><td>1</td><td>1</td><td>Social Sciences</td><td>Social Sciences</td><td>Sichuan</td><td>Sichuan</td><td>Urban</td><td>Urban</td><td>5</td><td>5</td></tr>
<tr><td>325</td><td>18.42</td><td>18.42</td><td>Female</td><td>Female</td><td>1</td><td>1</td><td>Engineering</td><td>Engineering</td><td>Guangdong</td><td>Guangdong</td><td>Urban</td><td>Urban</td><td>1</td><td>1</td></tr>
<tr><td>326</td><td>19.7</td><td>19.70</td><td>Female</td><td>Female</td><td>2</td><td>2</td><td>Engineering</td><td>Engineering</td><td>Guangdong</td><td>Guangdong</td><td>Urban</td><td>Urban</td><td>3</td><td>3</td></tr>
</table>

For Age, `generated` in `compare.csv` is the unrounded draw and `diff` is published minus
generated (always within the 0.005 rounding step).

## Supporting observations (`python checks.py`)

1. **The paper's age statistics are the recipe's parameters.** The text gives "M age = 21.16, SD = 1.79,
   range = 18–22". The column has mean 20.27, SD 1.03, range 18.01–21.99. A normal(21.16, 1.79)
   truncated to [18, 22] has mean 20.40 and SD 1.02. The rounded draws of that distribution equal
   all 326 ages.
2. **Sample size and missing data.** The Methods state 336 students; the sheet has 326 rows (the text
   also says "The final sample of 326 participants"). 177 of 326 are women (54.3%; the paper says 54.2%).
   The paper reports "missing data (2.5%)"; the sheet has no empty cell.
3. **Cut-points are round numbers.** For Year, Major, Origin and Pref_Outdoor the column is a monotone
   step function of the uniform draw. Each of the 12 observed cut-point intervals contains
   a round cumulative probability (for example Pref_Outdoor: 0.12, 0.30, 0.60 and 0.85; the
   narrowest interval, Major's first cut, is (0.1998, 0.2002)).
4. **Province** equals the two lowest bits of 326 consecutive 32-bit words, mapped 0–3 to
   Beijing, Guangdong, Sichuan, Shandong (the order the paper lists them).
5. **Marker variable.** The paper reports "rs = 0.02 to 0.05". In the dataset Pref_Outdoor correlates
   −0.03, −0.07, −0.05 and +0.05 with the four scale means.
6. **Table 1.** Dataset scale means are 3.47, 3.80, 3.96, 3.56 (Gratitude, Positive Reappraisal,
   Peace of Mind, Well-being); Table 1 prints 3.82, 4.15, 4.38, 3.97. Dataset alphas are
   0.86, 0.78, 0.83, 0.83 against 0.87, 0.81, 0.89, 0.86.
7. **Table 2.** All six dataset correlations (0.33–0.46) are lower than the printed ones (0.42–0.56).

## Not explained

- **The 26 item columns (GRAT1–6, PR1–4, POM1–7, WB1–18) and their four mean columns.** They do not
  reproduce under the recipe's continuing stream: no window of 20,000 normal draws after draw 2,022
  correlates with a scale mean beyond chance (`checks.py`, check 10), and the `rngdetect` screen of
  these columns (`screen/`) (CPU, input `screen/items_input.csv`, outputs `screen/screen_items_*.json`) found no hit in them. The one hit, Age, is the truncated-normal block above. Both CPU runs stopped at the tool's 600 s limit (`error: timeout after 600s`), so this negative is partial. Other seeds, generators or a multi-draw construction (latent
  factor plus noise) were not exhaustively tried.
- **Why the printed Age parameters equal the recipe's.** The text's "M age = 21.16, SD = 1.79"
  equals the truncated-normal parameters, not the column's statistics. We do not know how this came about.
- **Table 1 and 2 values** differ from the dataset's scale scores (observations 6 and 7); the source of
  the printed numbers is not identified.
- **ID** is 1–326 in order and takes no draws. **Year**'s labels 1–4 are not defined in the paper.

## Open checks

- Whether an earlier version of this dataset (a thesis, preprint or the authors' other work) exists
  was not searched.
- The wording of the survey items and response formats is not in the supplementary file; the
  Well-being items run 1–6 in the sheet, Gratitude and the others 1–5.

## Technical notes

- Stream: NumPy legacy `RandomState`, seed 999 (`numpy_legacy`; seeding by `init_genrand`).
  `random_sample` doubles each use two 32-bit words. `shuffle` of 326 items takes 460 words
  (230 doubles, with variable rejection sampling); `choice(..., p=...)` takes one double per row and
  compares it with the cumulative probabilities (`searchsorted`, side right); `choice` without `p`
  takes `randint(0, k, n)`, one 32-bit word per row (so Province uses 163 doubles' worth of words).
  The state after the last column is 4,046 words (2,023 doubles).
- Age is `ppf` of one uniform per row through the truncated normal, which is how SciPy's
  `truncnorm.rvs` draws; `replay.py` computes it with the standard library's `NormalDist.inv_cdf` and
  agrees with SciPy to 7e-15.
- An earlier automatic replay of Pref_Outdoor with an affine map of the draws (`1.1446 + 4.0174 u`,
  rounded) matched 294 of 311 cells; the true map is the cut-point step function above, which
  matches all 326.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 40359_2025_3445_MOESM1_ESM.xlsx [Sheet1], column 'Pref_Outdoor' | `np.random.seed(999)`, then `1.1445728391960415 + 4.017388710213377 * np.random.random_sample(2023)` | `rng(999)`, then `1.1445728391960415 + 4.017388710213377 * rand(2023, 1)` | 1697–2022 | 294 of 311 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `survey_dataset.csv` | Additional file 1, Sheet1, transcribed (326 × 47) |
| `replay.py` | regenerates the seven columns with NumPy, compares every cell, writes `compare.csv` |
| `compare.csv` | published, generated and diff for each cell |
| `checks.py` | consistency checks against the paper's text and tables |
| `screen/` | `rngdetect screen` input and output for the item columns (CPU runs stopped at the 600 s limit) |
| `requirements.txt` | `numpy`, `scipy` (`checks.py`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research was financially supported by the program of Philosophy and Social Science in Henan Province (Grant Number: 2023BKS020)."
