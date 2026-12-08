# Econometrics for Business Economics — Revision Sheet (Ch. 1 + Ch. 2)
Céline Vignes · UT Capitole TSM · BSc2 Global Management · 2026-27
Dataset used throughout: **employees** (n = 473, American company).

---
# CHAPTER 1 — Definitions & univariate analysis

## 1. Introduction

| Concept | Meaning |
|---|---|
| **Population** (size N) | The entire set of possible cases. Cases (= statistical units = individuals) need not be people: animals, objects (cars, phones), organisations, countries… |
| **Sample** (size n) | Subset of n cases of the population from which data are collected (used because of time, access, cost). |
| **Sampling** | Drawing a sample. *Probability-based* (e.g. simple random sampling) vs *not probability-based* (convenience, quota) → no guarantee of representativeness. |
| **Census** | The whole population is observed (the opposite of a sample). |
| **Descriptive statistics** | Describe / summarise a population **or** a sample. |
| **Inferential statistics** | Use sample data to infer unknown properties of the population (hypothesis tests, estimates). Relies on descriptive stats + probability. |
| **Variable** | Characteristic of cases that can take different values. Defined in the population, observed in the sample; gives one and only one value per individual. |
| **Dataset** | Table of raw data: **row = individual, column = variable**. |

### Types of variables
```
Variable ─┬─ Categorical ─┬─ Nominal   (no logical order: gender, nationality)
          │               └─ Ordinal   (logical order: baccalauréat mention, activity frequency)
          └─ Quantitative ─┬─ Discrete   (countable, few values: nb of children, years of education)
                           └─ Continuous (any value in an interval of ℝ: salary)
```
- A categorical variable may use **numeric codes** (ZIP code, 1=Male/2=Female, 0/1 **dummy variable**) — still categorical.
- Categories like "I don't know", "Others" are often added to make the list exhaustive.
- Quantitative: **always specify the unit**.
- Nature depends on data collection/precision: *age* = continuous (decimals) / discrete (months, babies 1–12 months) / ordinal (age groups "<25, 25-40…").

### Response vs explanatory variable
- **Y** = variable to be explained = dependent = endogenous = response = predicted = regressand.
- **X** = explanatory = independent = exogenous = control = predictor = regressor.

### Causal conclusions
- **Randomization** (randomly assigning participants to levels of X) controls confounding variables → a **causal conclusion** is possible (changes in Y are caused by changes in X).
- Without it: only an **association** (most frequent case) — no causal claim.
- Randomization ≠ random sampling.

## 2. Univariate analysis (each variable separately)

**Distribution** = how the values spread (descriptive: frequency of values; inferential: probability distribution of a random variable).
Tools: frequency tables, graphs, numerical measures (quantitative only).

### 2.1 Categorical variable
- **Frequency table** (category j):
  - absolute frequency **n_j** = count
  - relative frequency **f_j = n_j / n** (Σ f_j = 1)
  - cumulative relative frequency **φ_j = f_1 + … + f_j** (ordinal only)
- Example (pro_status): Worker 362 (0.765), Security agent 27 (0.057), Manager 84 (0.178), total 473.
- Plots: **bar chart** (y-axis n_j or f_j; preferred for ordinal) or **pie chart**.
- Only numerical measure available: the **mode**.

### 2.2.1 Discrete quantitative
- Frequency table with n_j, f_j, φ_j (φ_j = share with X ≤ v_j).
- Plots: **bar chart** (x = values, y = n_j or f_j) and **boxplot**.

### 2.2.2 Continuous quantitative
- Group values into k **classes [b_{j-1}, b_j[**; φ_j = share with X < b_j.
- **Frequency density d_j = f_j / (b_j − b_{j−1})** (relative frequency ÷ class width).
- **Histogram**: x = classes, y = **d_j** (area ∝ frequency). If classes have equal width, f_j, n_j and d_j are proportional so frequency can be used on the y-axis.
- Frequency table with classes is only needed to draw the histogram.

### 2.2.3 Numerical measures (X with data x_1…x_n)

**A. Location (central tendency)**

| Measure | Definition / formula | Notes |
|---|---|---|
| **Mode** | Most frequent value. Not necessarily unique (bimodal, multimodal). | Discrete: value with highest n_j. Continuous: **modal class** = highest density d_j. Only measure for categorical. |
| **Mean** x̄ | x̄ = (1/n) Σ x_i. Discrete table: x̄ = (1/n) Σ n_j v_j = Σ f_j v_j | Unit = unit of X. |
| **Median** Q₂ | Middle value of ordered data. | Discrete: lowest v_j with φ_j ≥ 0.5. Continuous: n odd → middle value (e.g. n=201 → 101st); n even → average of two middle values (n=200 → mean of 100th & 101st). **Robust**. |
| **Min / Max** | Smallest / largest observed value. | |
| **Percentile q_p** (p ∈ [0,1]) | Value such that at least p×100 % of observations are ≤ q_p. | See computation below. |

*Mean properties*
1. Σ(x_i − x̄) = 0
2. Σ(x_i − x̄)² is minimal (at x̄)
3. Affine change: Y = aX + b ⇒ ȳ = a·x̄ + b
4. Z = X + Y ⇒ z̄ = x̄ + ȳ
5. Mean of several data sets = weighted average using sample sizes
6. **Not robust** (outliers pull it strongly)

*Shape from mean vs median*
- Q₂ ≈ x̄ → symmetric (mean = median = mode)
- Q₂ < x̄ → **skewed to the right** (mode < Q₂ < x̄)
- Q₂ > x̄ → **skewed to the left** (x̄ < Q₂ < mode)

*Computing the p-th percentile*
- Continuous: sort data; k = p × n. If k is not an integer → round up, that position is q_p. If k is an integer → mean of the values at positions k and k+1.
- Discrete (table): lowest v_j such that φ_j ≥ p.
- Common: **quartiles** Q₁, Q₂, Q₃ (25/50/75 %, 4 equal parts), **deciles** (10 parts), **percentiles** (100 parts).
- R: `summary(salary)` → Min 15750, Q1 24000, Median 28800, Mean 34418, Q3 37050, Max 135000 (mean > median ⇒ right-skewed).

**B. Variation (dispersion)**

| Measure | Formula | Notes |
|---|---|---|
| **Range** | max − min | |
| **IQR** | Q₃ − Q₁ | spread around median; [Q₁,Q₃] contains 50 % of data; needed for boxplot |
| **Variance** | Var(X) = (1/n) Σ (x_i − x̄)² "average squared deviation" | |
| **König-Huygens** | Var(X) = (1/n) Σ x_i² − x̄² "mean of squares − square of mean" | Discrete: (1/n) Σ n_j v_j² − x̄² |
| **Std deviation** σ_X | √Var(X) | Same unit as X (variance unit = unit²) |
| **Coef. of variation** | CV(X) = σ_X / x̄ | For **positive** variables; unit-free. CV ≥ 0.25 → high dispersion; < 0.25 → low |

*Variance properties*: Var(X) ≥ 0; Var(X) = 0 ⇔ all x_i equal a constant k; **Y = aX + b ⇒ Var(Y) = a²·Var(X)** (shift b has no effect).

### 2.2.4 Boxplot
Summarises a quantitative distribution (discrete or continuous) and flags **outliers**.
- **Box**: Q₁ to Q₃; line inside = median.
- **Whisker limits**: b₋ = Q₁ − 1.5×IQR, b₊ = Q₃ + 1.5×IQR.
- **Adjacent values**: w_low = first observation ≥ b₋; w_up = last observation ≤ b₊.
- **Whiskers**: from w_low to Q₁ and from Q₃ to w_up (length ≤ 1.5×IQR).
- **Outliers**: observations beyond the limits, plotted individually.
- Read it for: outliers, dispersion (box length = IQR), shape:

| Shape | Median in box | Whiskers |
|---|---|---|
| Symmetric | in the middle | equal length |
| Right-skewed | Q₂ closer to Q₁ | lower whisker shorter than upper |
| Left-skewed | Q₂ closer to Q₃ | upper whisker shorter than lower |

### 2.3 Synthesis — what to do for each variable
- **Categorical**: frequency table + bar chart or pie chart.
- **Discrete quantitative**: frequency table + numerical measures + bar chart & boxplot.
- **Continuous quantitative**: (class table only for the histogram) + numerical measures + histogram & boxplot.

---
# CHAPTER 2 — Bivariate analysis

**Bivariate analysis** studies **two variables measured on the same individuals** (same rows of the data set) to find out whether and how they are related. Chapter 1 described each variable alone; here we ask: *does knowing X tell me something about Y?*

By convention **X = explanatory variable** (the one that may influence) and **Y = response variable** (the one that may be influenced). The method depends on the **type of both variables**:

| | X quantitative | X categorical |
|---|---|---|
| **Y quantitative** | scatter plot, covariance, **linear correlation r**, Pearson test | boxplots by group, conditional means, **t-test** (2 groups) / **ANOVA** (>2 groups) |
| **Y categorical** | (not covered) | **contingency table, χ² test**, conditional percentages |

Every inferential method below follows the same logic: describe the sample (graph + numbers) → **test** whether what we see in the sample is strong enough to claim the relationship exists in the whole **population**, not just by chance. That's why we start with hypothesis tests.

---
## 1. Hypothesis tests (the general framework)

**Why?** Our data is a *sample*. A correlation of 0.1 in a sample might be a fluke even if the true population relationship is zero. A hypothesis test is a formal decision rule that tells us whether the sample evidence is strong enough to rule out "pure chance".

### 1.1 Vocabulary
- **Population parameter**: unknown true value (e.g. population correlation ρ, population means μ₁, μ₂). Greek letters = population; Latin letters (r, x̄) = sample estimates.
- **H₀ (null hypothesis)**: the "nothing going on" statement we try to disprove (no relationship, no difference, equality). It always contains an **equality** (ρ = 0, μ₁ = μ₂, independence).
- **H₁ (alternative hypothesis)**: what we accept if H₀ is rejected; usually the opposite of H₀ (ρ ≠ 0, μ₁ ≠ μ₂, dependence). Here all tests are **two-sided** (≠): we do not specify the direction.
- **Decision**: either **reject H₀** or **do not reject H₀**. ⚠️ "Not reject" ≠ "H₀ is proven". It only means *not enough evidence against H₀* (like "not guilty" in court ≠ "innocent").

### 1.2 Errors

| | Don't reject H₀ | Reject H₀ |
|---|---|---|
| **H₀ true** | correct | **α = Type I error** (false alarm) |
| **H₁ true** | **β = Type II error** (missed detection) | correct |

- **α (level of significance)** = P(reject H₀ | H₀ true). Conventional choice: **α = 5 % = 0.05**: we accept a 5 % risk of wrongly claiming a relationship.
- **β** = P(don't reject H₀ | H₁ true). The **power** of a test is 1 − β.
- α and β cannot both be minimised at once (lowering one raises the other for a fixed sample size). We **fix α** (the more serious error is wrongly claiming an effect) and let β be whatever it is. This is why "not reject" is a weak conclusion: β is not controlled.

### 1.3 Mechanics of a test (the 5 steps — same for every test in this chapter)
1. **State H₀ and H₁.**
2. **Check validity conditions** (normality, sample size, expected counts…). A test is only reliable if its assumptions hold.
3. **Compute the test statistic**: a number computed from the sample whose distribution is **known if H₀ is true** (Normal, Student **t**, **χ²**, Fisher **F**). It measures "how far is the sample from what H₀ predicts?" — large values = far from H₀.
4. **Get the p-value** (software gives it) = probability, *assuming H₀ true*, of obtaining a statistic **at least as extreme** as the one observed. Small p-value ⇒ the sample would be very surprising under H₀ ⇒ doubt H₀.
5. **Decide**:
   - **p-value ≤ α** → **reject H₀** → result is **statistically significant**.
   - **p-value > α** → **do not reject H₀** → **not significant (ns)**.
   - Equivalent **critical-value approach**: reject H₀ if the observed statistic falls in the rejection region (e.g. |t_obs| > t_{1−α/2}).

### 1.4 Critical values, tails and how to write the conclusion
- **Two-sided tests** (t-tests, Pearson): H₁ uses "≠", so both very negative and very positive statistics are against H₀ → reject if **|t_obs| > t_{1−α/2}** (α/2 = 2.5 % in each tail when α = 5 %). For large df, t_{0.975} ≈ **1.96** (e.g. t_{0.975}(471) ≈ 1.965).
- **χ² test**: χ² ≥ 0 and only *large* values contradict independence → rejection region is **only the right tail**: reject if χ²_obs > q_{1−α}. For 2 df, q_{0.95} = **5.99**.
- **p-value vs critical value** always give the same decision. Example: χ²_obs = 79.7 ≫ 5.99, so p is tiny.
- **Writing a conclusion (exam template):** "p-value = … ≤ α = 5 %, so we reject H₀: at the 5 % level there is a significant [linear correlation / relationship / difference of means] between X (…) and Y (…)." If p > α: "we do not reject H₀: no significant [relationship] was detected."
- **Significant ≠ important.** With a large n even a tiny r or tiny difference becomes significant; always also report the size (r, difference of means, profiles).

⚠️ The p-value is **not** the probability that H₀ is true, and a significant result says nothing about the *size* or *importance* of the effect — only that it is unlikely to be chance.

---
## 2. Two quantitative variables (X explanatory, Y response)

Question: is there a **linear relationship** between X and Y — do large values of X go with large (or small) values of Y?

### 2.1 Scatter plot (nuage de points)
- Draw **one point (x_i, y_i) per individual**; X on the horizontal axis, Y on the vertical axis. Always do this **first**: it reveals the shape of the relation, outliers, and whether a linear summary even makes sense.

| Pattern | What you see | Meaning |
|---|---|---|
| **Perfect linear** | all points exactly on a line Y = aX + b | a > 0 → positive; a < 0 → negative |
| **Linear correlation** | points scattered around a rising (positive) or falling (negative) line | the tighter the cloud around the line, the stronger the relation |
| **No correlation** | shapeless cloud | knowing X does not help predict Y |
| **Non-linear** | points follow a curve (e.g. U-shape) | a linear coefficient is misleading; may be **linearised** by transforming a variable (log, exp, square…) |

### 2.2 Covariance
**Idea:** for each individual, look at whether x_i and y_i are on the **same side of their means**. If both above or both below their means, the product (x_i − x̄)(y_i − ȳ) is positive; if on opposite sides, negative. Cov is the average of these products.

- **Definition:** Cov(X,Y) = (1/n) Σ (x_i − x̄)(y_i − ȳ)
- **König-Huygens (computational shortcut):** Cov(X,Y) = (1/n) Σ x_i y_i − x̄·ȳ  → "mean of the products minus product of the means" (analogue of Var = mean of squares − square of mean).
- **Sign:**
  - Cov > 0 → **positive** linear relation (X ↑ ⇒ Y tends to ↑)
  - Cov < 0 → **negative** linear relation (X ↑ ⇒ Y tends to ↓)
  - Cov = 0 → **no linear** correlation
- **Unit** = unit of X × unit of Y, and its **size is not interpretable** (changing from € to k€ changes it). Only the **sign** is informative → that's why we standardise it into r (§2.3).
- **Properties:** Cov(X,Y) = Cov(Y,X) (symmetric); Cov(X,X) = Var(X); Cov(aX+b, cY+d) = **a·c**·Cov(X,Y) (shifts b, d have no effect; scale factors multiply).

**Why it works / how to read it**
- Cov is a *mean of products of deviations from the means*, exactly like Var(X) = mean of (x_i − x̄)², which is why Cov(X,X) = Var(X).
- Points in the top-right and bottom-left quadrants (relative to (x̄, ȳ)) push Cov up; points in the top-left and bottom-right push it down. Cov > 0 means the first group dominates.
- Cov cannot tell you "strong" or "weak": multiplying X by 1000 multiplies Cov by 1000 (property Cov(aX, Y) = a·Cov(X,Y)) without changing the relationship. Hence correlation.

**Worked example** (X = start_sal, Y = salary, n = 473; Σx = 8045.375, Σy = 16279.92, Σxy = 332856.2)
1. x̄ = 8045.375/473 = **17.009**; ȳ = 16279.92/473 = **34.418**
2. mean of products = 332856.2/473 = 703.75
3. product of means = 17.009 × 34.418 = 585.4
4. Cov = 703.75 − 585.4 ≈ **118.28 > 0** → positive linear relation: higher starting salary goes with higher current salary.

### 2.3 Linear correlation coefficient r
**Idea:** divide the covariance by both standard deviations to remove units and scale.

- **r(X,Y) = Cov(X,Y) / (σ_X · σ_Y)**, always **−1 ≤ r ≤ 1**, unit-free, symmetric in X and Y.
- **Sign = direction** (+ rising, − falling); **|r| = strength** of the *linear* relation.

| r | Interpretation |
|---|---|
| r = 1 / r = −1 | perfect positive / negative linear relation (all points on a line) |
| \|r\| close to 1 (e.g. > 0.7) | strong linear correlation |
| \|r\| around 0.3–0.7 | moderate |
| r ≈ 0 | **no linear** correlation — ⚠️ a non-linear relation (e.g. U-shape) can still exist; always look at the scatter plot |

- **Invariance:** r(aX+b, cY+d) = sign(ac)·r(X,Y). Changing units (€ → k€) leaves |r| unchanged; flipping the sign of one variable flips the sign of r. Follows from Cov(aX+b, cY+d) = ac·Cov and σ_{aX+b} = |a|σ_X.
- **Variance share (extra):** r² = proportion of the variation of Y "explained" by the linear relation with X (here r² = 0.880² ≈ 0.775 → about 77.5 % of salary variation is linearly associated with starting salary). Not in the slides; useful for interpretation.
- ⚠️ **Correlation ≠ causation**: X and Y may both be driven by a third variable.
- r is sensitive to outliers (it uses means).

**Worked example** (Σx² = 166136.2, Σy² = 698245.9)
1. Var(X) = 166136.2/473 − 17.009² = 351.24 − 289.31 ≈ **61.92**
2. Var(Y) = 698245.9/473 − 34.418² = 1476.2 − 1184.6 ≈ **291.58**
3. r = 118.28 / √(61.92 × 291.58) = 118.28 / 134.37 ≈ **0.880** → strong positive linear correlation.

### 2.4 Pearson correlation test
**Why?** r is computed on a sample, so it is an **estimate** of the unknown population correlation **ρ**. Even if ρ = 0, a sample r will rarely be exactly 0. The test asks: *is r far enough from 0 to conclude ρ ≠ 0?*

1. **Hypotheses:** H₀: ρ = 0 (no linear correlation in the population) vs H₁: ρ ≠ 0.
2. **Validity:** X and Y approximately **normal**, or **n large**.
3. **Statistic:** **T = √(n−2) · r / √(1 − r²)**. Intuition: the bigger |r| and the bigger n, the larger |T|. Under H₀, **T ~ Student t(n−2)** (n−2 degrees of freedom: two parameters were estimated).
4. **Decision:** reject H₀ if |t_obs| > t_{1−α/2}(n−2) **or** p-value ≤ α. If rejected → **significant linear correlation** (r is "statistically different from 0"). If not → we cannot claim any linear relation.

**Example:** R `cor.test(start_sal, salary)` → t = 40.259, df = 471, p < 2.2e-16 ⇒ reject H₀ (very significant); r = 0.880, 95 % confidence interval for ρ = [0.858, 0.899] (it does not contain 0, consistent with rejection).
Check by hand: √471 × 0.880
**Reading the output line by line:** `t = 40.259` = T statistic; `df = 471` = n − 2 = 473 − 2; `p-value < 2.2e-16` = essentially 0 (R's smallest displayed value); `alternative hypothesis: true correlation is not equal to 0` = H₁ two-sided; `95 percent confidence interval 0.858–0.899` = plausible values of the population ρ; `cor 0.8802` = sample r.
**Decision by critical value:** t_{0.975}(471) ≈ 1.965; 40.26 ≫ 1.965 → reject H₀.
**Why n−2?** Computing r requires estimating the mean of X and of Y (2 parameters), which uses up 2 degrees of freedom.
**Cautions:** (i) the test only checks *linear* correlation; (ii) a significant ρ ≠ 0 does not mean ρ is large (large n detects tiny correlations); (iii) not rejecting H₀ does not prove independence; (iv) outliers can create or destroy a correlation → look at the scatter plot.
 / √(1 − 0.880²) = 21.70 × 0.880 / 0.474 ≈ 40.26 ✓.

---
## 3. Two categorical variables

Question: are X and Y **independent** (knowing the category of X tells nothing about the distribution of Y), or **associated**?

### 3.1 Contingency table (cross-tabulation)
- Rows = categories of X (I of them), columns = categories of Y (J of them).
- **n_ij** = **observed count** of individuals in row i and column j.
- **Marginal totals:** row totals **n_i.**, column totals **n_.j**; **grand total n**. (The margins are just the univariate frequency tables of X and Y.)

**Example** gender × pro_status (columns: Worker / Security agent / Manager):

| | Worker | Security | Manager | Total n_i. |
|---|---|---|---|---|
| Female | 206 | 0 | 10 | 216 |
| Male | 156 | 27 | 74 | 257 |
| **Total n_.j** | 362 | 27 | 84 | **473** |

### 3.2 Chi-square (χ²) test of independence**Marginal distributions (check):** 362/473 = 76.5 % worker, 27/473 = 5.7 % security agent, 84/473 = 17.8 % manager; 216/473 = 45.7 % female, 257/473 = 54.3 % male. Under independence, **each gender would have these same 76.5/5.7/17.8 % proportions** — that is exactly what e_ij encodes (e.g. 45.7 % of 362 workers = 165.31 women).
**Properties of e_ij:** row sums and column sums of the e_ij table equal those of the n_ij table (e.g. 165.31 + 12.33 + 38.36 = 216), so only (I−1)(J−1) cells are free → that is the number of degrees of freedom.


**Idea:** compute what the counts **would be if X and Y were independent** (expected counts), then measure how far the observed counts are from them.

1. **Expected frequency under independence:** **e_ij = n_i. × n_.j / n**.
   *Why?* If independent, the share of column j is the same in every row: P(row i and col j) = P(row i)·P(col j) = (n_i./n)(n_.j/n); multiply by n to get a count.
   Example: e(Female, Worker) = 216 × 362 / 473 = **165.31**; e(Female, Security) = 216 × 27/473 = **12.33**; e(Female, Manager) = 216 × 84/473 = **38.36**; Male: 196.69 / 14.67 / 45.64.
2. **Hypotheses:** H₀: X and Y independent vs H₁: not independent (associated).
3. **Validity:** all expected counts **e_ij > 5** (the χ² approximation breaks down otherwise) — otherwise use **Fisher's exact test** (or merge categories). ⚠️ The condition concerns **expected**, not observed, counts.
4. **Statistic:** **χ² = Σ_i Σ_j (n_ij − e_ij)² / e_ij** (sum over all I×J cells).
   - χ² = 0 ⇔ n_ij = e_ij everywhere ⇔ perfect independence. The larger χ², the stronger the departure from independence.
   - Squaring avoids positive and negative gaps cancelling; dividing by e_ij makes gaps comparable across cells of different sizes.
5. **Distribution under H₀:** **χ² ~ χ²((I−1)(J−1))**, degrees of freedom = (number of rows − 1) × (number of columns − 1).
6. **Decision:** reject H₀ if χ²_obs > q_{1−α} (critical value of the χ² distribution; the test is **one-sided to the right** since χ² ≥ 0 and only large values are against H₀) **or** p-value ≤ α. Rejected → **significant relationship** between X and Y.

**Example:** `chisq.test(gender, pro_status)` → χ² = 79.713, df = (2−1)(3−1) = 2, p < 2.2e-16 → reject independence: gender and professional status are related.

**Where does the dependence come from? — contributions.** c_ij = (n_ij − e_ij)² / e_ij, so χ² = Σ c_ij.
- If the test is significant, look at the **largest contributions**:
  - **n_ij > e_ij** → the cell is **over-represented** compared with independence;
  - **n_ij < e_ij** → **under-represented**.
- Example contributions: Female–Worker 10.02, Female–Security 12.33, **Female–Manager 20.97**, Male–Worker 8.42, Male–Security 10.36, Male–Manager 17.62 (sum = 79.72 ✓). Biggest: Female–Manager (observed 10 < expected 38.36 → women are **under-represented** among managers) and Male–Manager (74 > 45.64 → men **over-represented**). Female–Security: 0 observed vs 12.33 expected → under-represented.

**Checking the validity condition on the example:** smallest expected count = 12.33 (Female–Security) > 5 ✓, so the χ² test is valid.
**Critical-value check:** df = 2, q_{0.95} = 5.99; 79.71 ≫ 5.99 → reject.
**Conclusion in words:** the distribution of professional status differs between women and men (95.4 % of women are workers vs 60.7 % of men; 28.8 % of men are managers vs 4.6 % of women).

⚠️ χ² tells you *whether* there is an association, not its **direction or strength in an easy scale**; use profiles (§3.3) to describe it.

### 3.3 Conditional percentages (profiles)
Raw counts are hard to compare when groups have different sizes, so convert to percentages **within** a group.
- **Row profile** (conditional distribution of Y given X): divide n_ij by the row total n_i. → each row sums to 100 %; read **across a row**. Example: among women, 206/216 = 95.4 % worker, 0 % security, 4.6 % manager; among men, 60.7 % / 10.5 % / 28.8 %.
- **Column profile** (distribution of X given Y): divide n_ij by the column total n_.j → each column sums to 100 %; read **down a column**.
- **Independence ⇔ all row profiles are identical** (and equal to the marginal distribution of Y). The more different the profiles, the stronger the association.
- **Graphs:** **mosaic plot** (rectangle areas ∝ counts), **multiple bar charts** (side-by-side or stacked bars of the profiles).
- Choose the profile direction so that it compares the **categories of the explanatory variable X**.

---
## 4. Quantitative Y vs categorical X

Question: does the **mean of Y differ between the groups** defined by X?

### 4.1 Categorical variable with 2 categories
**Describe first**
- **Side-by-side boxplots** of Y for each category of X (e.g. salary by gender): compare medians, spread, outliers and shape visually.
- **Conditional (group) statistics** for group i = 1, 2 with n_i individuals and values y_ik:
  - **Conditional mean** ȳ_i = (1/n_i) Σ_k y_ik
  - **Conditional variance** σ_i² = (1/n_i) Σ_k y_ik² − ȳ_i² (König-Huygens inside each group)
  - In R: `tapply(salary, gender, mean)` / `tapply(salary, gender, var)`.
  - Example: mean salary Female **26.03** vs Male **41.47**; variance 57.1 vs 381.5.

**Then test: two-sample t-test**
- H₀: μ₁ = μ₂ vs H₁: μ₁ ≠ μ₂ (the **population** conditional means are equal ⇔ X has no effect on the mean of Y ⇔ X and Y are not related).
- **Validity:** the two samples are **independent**; Y is approximately **normal in each group** (or n_i large); and, for the classical version, **equal conditional variances** (homoscedasticity) — which must itself be tested first.

**Why equal variances matter:** the classical t-test pools both groups' variances into one common estimate S². If the true variances differ a lot (here 57 vs 382, a ratio ≈ 6.7), that pooled estimate is misleading and p-values become unreliable, especially with unequal group sizes. Hence the 2-step procedure.

**Step 1 — Levene's test** (homogeneity of variances)
- H₀: σ₁² = σ₂² vs H₁: σ₁² ≠ σ₂²; decide with the p-value (reject if ≤ α).
- ⚠️ Unusual situation: here we would **like not to reject** H₀, because equal variances allow the classical t-test.

**Step 2 — t-test (choose the version according to Levene)**
- **Levene NOT rejected (variances equal)** → classical (Student) test:
  - **Pooled variance** S² = [(n₁−1)σ₁² + (n₂−1)σ₂²] / (n₁+n₂−2) — a weighted average of the two group variances, bigger groups weighing more. (Strictly, the (n_i−1) weights go with the *sample* variances that use divisor n_i−1, which is what R returns; follow the course's formula as written.)
  - **T = (Ȳ₁ − Ȳ₂) / ( S · √(1/n₁ + 1/n₂) )** = observed difference of means divided by its standard error.
  - Under H₀: **T ~ t(n₁+n₂−2)**. Reject if |t_obs| > t_{1−α/2} or p ≤ α.
- **Levene rejected (variances differ)** → **Welch two-sample t-test**: same idea but the standard error uses each group's variance separately, and the degrees of freedom are approximated (not an integer; given by software).

**Levene's test in more detail:** it compares the *spread* of each group (it works on the absolute deviations of observations from the group's centre — here `center = median`, as printed in the R output) with an F-type statistic; H₀ = same variance in both groups. R: `leveneTest(salary, gender)` → F = 51.113, df = 1 (groups − 1) and 471 (n − groups), p = 3.346e-12 ≤ 0.05 → reject H₀: **variances are not equal** → go to Welch.

**Welch statistic (for unequal variances):** T = (Ȳ₁ − Ȳ₂) / √(σ̂₁²/n₁ + σ̂₂²/n₂); under H₀ T ≈ t(ν) with ν from the Welch–Satterthwaite formula ν = (a+b)² / (a²/(n₁−1) + b²/(n₂−1)), a = σ̂₁²/n₁, b = σ̂₂²/n₂. (σ̂² = sample variances as returned by R `var`, divisor n−1.)

**Hand-check of the Welch output** (n₁ = 216 women, n₂ = 257 men; means 26.032 and 41.467; variances 57.124 and 381.536):
1. Difference of means = 26.032 − 41.467 = **−15.435**
2. a = 57.124/216 = 0.2645; b = 381.536/257 = 1.4846; SE = √(0.2645 + 1.4846) = **1.3225**
3. t = −15.435 / 1.3225 = **−11.671** ✓ (matches R)
4. ν = 1.7491² / (0.2645²/215 + 1.4846²/256) = 3.0594 / 0.008771 ≈ **342.39** ✓ (non-integer df, typical of Welch)
5. 95 % CI = difference ± t_{0.975}(342) × SE = −15.435 ± 1.967 × 1.3225 = **[−18.04, −12.83]** ✓
6. Since |t| = 11.67 ≫ 1.97 (and 0 ∉ CI), reject H₀.

**CI ↔ test link:** a two-sided test at α = 5 % rejects H₀: μ₁ = μ₂ exactly when 0 lies **outside** the 95 % CI of μ₁ − μ₂.
**Sign of t:** negative because Ȳ_F < Ȳ_M (group 1 = Female); swapping the group order flips the sign but not the conclusion.
**For comparison, the pooled (classical) version** would give S = 15.28 and T = −10.94 — also significant here, but its assumption of equal variances is violated, so it is not the appropriate one.

**Example:** Levene F = 51.113, p = 3.3e-12 ≤ 0.05 → variances differ (57.1 vs 381.5) → use Welch: t = −11.671, df = 342.39, p < 2.2e-16 → reject H₀: **salaries differ significantly by gender**. 95 % CI of the difference μ_F − μ_M = [−18.04, −12.83] (does not contain 0; women earn 13–18 units less on average). In R: `leveneTest(salary ~ gender)`, `t.test(salary ~ gender, var.equal = FALSE)`.

### 4.2 Categorical variable with more than 2 categories (ANOVA)
Listed in the outline of Chapter 2, but **the PDF ends at slide 41 of 49** (the ANOVA slides were not in the file). Send the missing slides and I'll add this section. (Idea in one line: ANOVA generalises the t-test to k > 2 groups; H₀: μ₁ = … = μ_k, tested with a Fisher F statistic.)

---
## Quick decision guide
1. Variable types? → pick univariate tools (Ch.1 §2.3).
2. Two variables:
   - quant–quant → scatter plot, r, Pearson test (H₀: ρ=0, t(n−2)).
   - cat–cat → contingency table, χ² test (e_ij > 5, df=(I−1)(J−1)), conditional % / mosaic.
   - quant–cat (2 groups) → side-by-side boxplots, Levene then (Welch) t-test.
3. Always: p-value ≤ α (5 %) ⇒ reject H₀ ⇒ significant relationship; association ≠ causation unless randomized.

## Formula memo
- f_j = n_j/n · φ_j = Σ f · d_j = f_j/(b_j − b_{j−1})
- x̄ = (1/n)Σx_i · Var = (1/n)Σx_i² − x̄² · σ = √Var · CV = σ/x̄ · IQR = Q₃ − Q₁
- Y = aX+b: ȳ = ax̄+b, Var(Y) = a²Var(X)
- Boxplot limits: Q₁ − 1.5·IQR, Q₃ + 1.5·IQR
- Cov = (1/n)Σx_iy_i − x̄ȳ · r = Cov/(σ_Xσ_Y) · T = √(n−2)·r/√(1−r²) ~ t(n−2)
- e_ij = n_i.n_.j/n · χ² = Σ(n_ij−e_ij)²/e_ij ~ χ²((I−1)(J−1))
- S² = [(n₁−1)σ₁²+(n₂−1)σ₂²]/(n₁+n₂−2) · T = (Ȳ₁−Ȳ₂)/(S√(1/n₁+1/n₂)) ~ t(n₁+n₂−2)
- Welch: T = (Ȳ₁−Ȳ₂)/√(σ̂₁²/n₁+σ̂₂²/n₂) ≈ t(ν) · 95 % CI = diff ± t_{0.975}·SE
- Critical values: t_{0.975} ≈ 1.96 (large df) · χ²_{0.95}(2) = 5.99 · r² = share of variance explained (extra)

## Common mistakes to avoid (Ch. 2)
- Saying "we accept H₀" → say "we do not reject H₀".
- Reading p-value as P(H₀ true).
- Interpreting r ≈ 0 as "no relationship" (only no *linear* one) or r ≠ 0 as causation.
- Checking χ² validity on observed counts instead of **expected** counts (e_ij > 5).
- Forgetting Levene before the t-test, or reading Levene's "not reject" as a bad outcome (it is the desired one).
- Using row profiles when the explanatory variable is the column variable (or vice-versa).
