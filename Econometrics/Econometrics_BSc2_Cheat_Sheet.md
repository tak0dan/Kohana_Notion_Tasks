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

Which method depends on the variable types:

| | Quantitative | Categorical |
|---|---|---|
| **Quantitative** | linear correlation r | ANOVA / t-test |
| **Categorical** | ANOVA / t-test | contingency table + χ² |

## 1. Hypothesis tests
- **Hypothesis test**: decision rule between two hypotheses about a population parameter.
- **H₀ (null)**: the hypothesis being tested. **H₁ (alternative)**: usually the opposite of H₀.
- Decision: **reject** or **not reject** H₀ based on a sample.

| | Don't reject H₀ | Reject H₀ |
|---|---|---|
| **H₀ true** | correct | **α = Type I error** (level of significance) |
| **H₁ true** | **β = Type II error** | correct |

- α = probability of rejecting H₀ when it is true. Only one error is controlled: we fix α (usually **5 %**), the more serious error → control the risk of wrongly rejecting H₀.
- **Test statistic**: function of the sample with a known distribution under H₀ (Normal, Student t, χ², Fisher F).
- **p-value**: probability of getting a test statistic as or more extreme than the sample's, **assuming H₀ true**.
- **Decision**: p-value ≤ α → reject H₀ (test **significant**); p-value > α → don't reject (**not significant**, ns).
- Critical-value approach is equivalent.

## 2. Two quantitative variables (X explanatory, Y response)

### 2.1 Scatter plot
One point (x_i, y_i) per individual; x-axis = X, y-axis = Y. Patterns:
- **Perfect linear**: points on a line, Y = aX + b (a>0 positive, a<0 negative).
- **Linear correlation**: points around a line (positive/negative); tighter cluster = stronger relationship.
- **No correlation**: no pattern.
- **Non-linear**: points around a curve (e.g. U-shape) → may be linearised by transforming variables (log, exp, square).

### 2.2 Covariance
- Cov(X,Y) = (1/n) Σ (x_i − x̄)(y_i − ȳ)
- **König-Huygens**: Cov(X,Y) = (1/n) Σ x_i y_i − x̄·ȳ ("mean of products − product of means")
- Sign: **> 0** positive linear relation; **< 0** negative; **= 0** no linear correlation. Unit = unit X × unit Y (not specified).
- Properties: Cov(X,Y) = Cov(Y,X); Cov(X,X) = Var(X); Cov(aX+b, cY+d) = ac·Cov(X,Y).
- **Worked example** (start_sal X, salary Y; Σx=8045.375, Σy=16279.92, Σxy=332856.2, n=473): x̄ = 17.009, ȳ = 34.418, Cov = 332856.2/473 − 17.009×34.418 ≈ **118.28 (> 0)** → positive linear relation: higher starting salary tends to go with higher salary.

### 2.3 Linear correlation coefficient
- **r(X,Y) = Cov(X,Y) / (σ_X σ_Y)**, with −1 ≤ r ≤ 1. Unit-free.
- **Sign** = direction; **absolute value** = strength.
- r = 1: perfect positive; r = −1: perfect negative; |r| near 1: strong linear correlation; r near 0: no *linear* correlation (another type of relation may exist, e.g. U-shape).
- **Worked example** (Σx²=166136.2, Σy²=698245.9): Var(X) = 61.92, Var(Y) = 291.58 → r = 118.28/√(61.92×291.58) ≈ **0.880** (strong positive).

### 2.4 Pearson correlation test
r is the **sample** correlation, an estimate of ρ (unknown **population** correlation).
- H₀: ρ = 0 (no linear correlation) vs H₁: ρ ≠ 0
- Validity: X and Y normal (or n large).
- Statistic: **T = √(n−2) · r / √(1−r²)**; under H₀, **T ~ Student t(n−2)**.
- Decision: reject H₀ if |t_obs| > t_{1−α/2} (n−2 df) **or** p-value ≤ α. If rejected → significant linear correlation.
- Example: R `cor.test(start_sal, salary)` → t = 40.259, df = 471, p < 2.2e-16 ⇒ reject H₀; r = 0.880, 95 % CI [0.858, 0.899]. (Check: √471 × 0.8802/√(1−0.8802²) = 40.26 ✓.)

## 3. Two categorical variables

### 3.1 Contingency table
Rows = categories of X, columns = categories of Y; **n_ij** = observed count (row i, column j); row totals **n_i.**, column totals **n_.j**, grand total n.
Example gender × pro_status: Female 206 / 0 / 10 (216); Male 156 / 27 / 74 (257); totals 362 / 27 / 84 (473).

### 3.2 Chi-square (χ²) test of independence
- **Expected frequency** (under independence): **e_ij = n_i. × n_.j / n**.
- **χ² = Σ_i Σ_j (n_ij − e_ij)² / e_ij**; χ² = 0 ⇔ perfect independence (n_ij = e_ij everywhere).
- H₀: X and Y independent vs H₁: not independent.
- Validity: **all e_ij > 5**, otherwise use **Fisher's exact test**.
- Under H₀: **χ² ~ χ²((I−1)(J−1))** (I, J = number of categories).
- Decision: reject H₀ if χ²_obs > q_{1−α} (critical value) or p-value ≤ α. Rejected → significant relationship.
- Example: `chisq.test(gender, pro_status)` → χ² = 79.713, df = 2, p < 2.2e-16 → reject independence.
- **Contributions** c_ij = (n_ij − e_ij)²/e_ij (χ² = Σ c_ij). If the test is significant, look at the largest c_ij: **n_ij > e_ij → cell over-represented** vs independence; **n_ij < e_ij → under-represented**. (Example: biggest contributions are Female–Security agent 12.33 and Female–Manager 20.97 etc.)

### 3.3 Conditional percentages (profiles)
- **Row profile**: divide n_ij by row total n_i. (distribution of Y given X; read by row).
- **Column profile**: divide n_ij by column total n_.j (distribution of X given Y; read by column).
- Graphs: **mosaic plot**, **multiple bar charts** (side-by-side or stacked).

## 4. Quantitative Y vs categorical X

### 4.1 Categorical variable with 2 categories
- Graph: **side-by-side boxplots** of Y by category of X (e.g. salary by gender).
- **Conditional mean** ȳ_i = (1/n_i) Σ_k y_ik and **conditional variance** σ_i² = (1/n_i) Σ y_ik² − ȳ_i² for group i = 1, 2.
  Example (R `tapply`): salary mean Female 26.03 vs Male 41.47; variance 57.1 vs 381.5.

**Two-sample t-test** (H₀: μ₁ = μ₂ vs H₁: μ₁ ≠ μ₂ — conditional means equal).
Validity: independent samples; Y normal in each group (or large n_i); **equal conditional variances**.

- **Step 1 — Levene's test** of homogeneity of variance: H₀: σ₁² = σ₂² vs H₁: σ₁² ≠ σ₂². Use p-value (reject if ≤ α). ⚠️ Here we would like **not to reject** H₀.
- **Step 2 — t-test**:
  - If Levene not rejected: pooled variance **S² = [(n₁−1)σ₁² + (n₂−1)σ₂²] / (n₁+n₂−2)**; **T = (Ȳ₁ − Ȳ₂) / (S·√(1/n₁ + 1/n₂))**; under H₀ **T ~ t(n₁+n₂−2)**; reject if |t_obs| > t_{1−α/2} or p ≤ α.
  - If Levene rejected: use the **Welch two-sample t-test** (unequal variances).
- Example: Levene F = 51.113, p = 3.3e-12 → variances differ → Welch test: t = −11.671, df = 342.39, p < 2.2e-16 → reject H₀: salaries differ significantly by gender (95 % CI of difference [−18.04, −12.83]).

### 4.2 Categorical variable with more than 2 categories (ANOVA)
Listed in the outline of Chapter 2, but **the PDF you sent ends at slide 41 of 49** (the last pages with ANOVA were not in the file). Send the missing slides and I'll add this section.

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
