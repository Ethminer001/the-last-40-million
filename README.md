# The Last 40 Million

**Statistical drivers of financial exclusion in Nigeria.**

Every Nigerian fintech pitch deck has the same slide. Agent network expansion. Deeper rural penetration. Close the proximity gap. It is the gospel of the entire sector.

This project ran the numbers on 26,930 Nigerian adults to find out if that story is actually true.

It isn't. Not the way everyone assumes.

"Banks too far away" differed by 5.7 percentage points between rural and urban excluded respondents. "Not enough money" differed by 0.2 points across the same divide. The barrier keeping a rural woman in Kogi out of formal finance is statistically identical to the one keeping an urban woman in Mushin out. Poverty does not care about geography. And a cash crunch that pushed the entire country toward digital finance converted exactly 0.8% of the excluded population.

The infrastructure was there. The structural barriers were not going anywhere.

---

**[Live Dashboard](https://the-last-40-million.vercel.app)** — interactive findings, all six modules

**[Findings Report](The_Last_40_Million_Olowu_Aduragbemi.pdf)** — 14-page statistical analysis PDF

---

## What This Project Answers

Which excluded Nigerians are financially ready but structurally blocked, versus genuinely unreachable right now, and what does each group need?

That distinction turns a 40-million-person headline into a product strategy. It is the question every Moniepoint, OPay, and PalmPay growth team is spending real money trying to answer. This analysis uses EFInA's 2023 nationally representative survey of 28,392 respondents to answer it with statistical proof.

---

## Five Headline Findings

**1. Education dominates everything.**
With a Large effect size (Cramer's V = 0.4159), education outperforms geography, income, and gender combined as a predictor of exclusion. After controlling for all other variables, a Nigerian adult with no formal education is 34 times more likely to be excluded than a university graduate.

**2. Poverty is the floor, not distance.**
Urban and rural excluded populations cite poverty barriers at nearly identical rates. "Not enough money" differed by 0.2 points between rural and urban. "Income not regular" by 0.6 points. Agent network expansion alone cannot reach people who have nothing to transact with.

**3. The gender gap is a proxy for structural disadvantage.**
The raw gap is real: women excluded at 35.6% vs men at 31.4%. After controlling for education, income, sector, and region in logistic regression, gender loses statistical significance entirely (adjusted OR = 0.940, ns). Women are not excluded because of their gender. They are excluded because the system failed them before they ever reached a bank.

**4. NGN 50,000/month is the financial inclusion threshold.**
Exclusion risk flattens above this income level. Below it, every bracket is significantly more excluded. This is a product pricing and targeting signal, not just a demographic observation.

**5. The Naira redesign did not convert the excluded.**
Only 0.8% of excluded adults started banking more during the 2023 cash crunch. The policy reshuffled behaviour among the already-included and left the excluded population structurally untouched. A cash crisis cannot fix poverty.

---

## Six Analytical Modules

| Module | Notebook | What It Covers |
|--------|----------|----------------|
| 01 | `01_data_loading_and_exploration.ipynb` | Dataset setup, variable decoding, outcome variable construction |
| 02 | `02_inclusion_profile.ipynb` | Who is excluded — demographic profiling, regional analysis, education and income gradients |
| 03 | `03_barrier_analysis.ipynb` | Why they are excluded — 24-barrier national ranking, urban vs rural breakdown, the Ready but Unreached segment |
| 04 | `04_hypothesis_testing.ipynb` | Chi-square tests, Cramer's V effect sizes, 95% confidence intervals on all key estimates |
| 05 | `05_logistic_regression.ipynb` | Binary logistic regression — 22 predictors, odds ratios with CIs, gender confounding resolution, income threshold identification |
| 06 | `06_naira_redesign_impact.ipynb` | Natural experiment — policy impact analysis, permanent disengagement profiling, North West hypothesis testing and correction |

---

## Key Numbers

| Finding | Value |
|---------|-------|
| Adult respondents | 26,930 |
| Formally excluded | 33.6% [95% CI: 33.1%, 34.2%] |
| Rural exclusion rate | 46.5% |
| Rural women excluded | 50.3% |
| No Education exclusion rate | 72.5% [95% CI: 71.0%, 73.9%] |
| University Level exclusion rate | 3.3% [95% CI: 2.8%, 3.9%] |
| Education effect size (Cramer's V) | 0.4159 — Large |
| Gender effect size (Cramer's V) | 0.0737 — Negligible |
| Logistic regression observations | 26,361 |
| McFadden Pseudo R² | 0.2590 |
| No Education odds ratio | 34.15x vs university graduate |
| Excluded who responded to Naira redesign | 0.8% |
| Ready but Unreached segment | 211 adults |

---

## Data Source

**EFInA Access to Financial Services in Nigeria 2023 Survey (A2F 2023)**

Obtained directly from EFInA under research licence. 28,392 total respondents (26,930 adults aged 18+), 1,613 variables, nationally representative across all six geopolitical zones with revised NBS population weights. This is the primary financial inclusion reference dataset used by the CBN, World Bank, and major Nigerian fintechs.

The raw `.sav` file is not included in this repository due to GitHub file size limits. Request access directly from EFInA at [efina.org.ng](https://efina.org.ng) — approval is free and typically immediate.

---

## Tech Stack

| Layer | Tools |
|-------|-------|
| Data analysis | Python — Pandas, NumPy |
| Statistical testing | SciPy, statsmodels |
| Machine learning | Scikit-learn, logistic regression |
| Visualization | Matplotlib, Seaborn |
| Dashboard | HTML, CSS, JavaScript — deployed on Vercel |
| Data format | SPSS (.sav) read via pyreadstat |

---

## How to Reproduce

```bash
# Clone the repo
git clone https://github.com/Ethminer001/the-last-40-million.git
cd the-last-40-million

# Install dependencies
pip install pandas numpy matplotlib seaborn scipy statsmodels pyreadstat scikit-learn

# Request the EFInA A2F 2023 dataset from efina.org.ng
# Save as: A2F 2023 Revised dataset with Revised weights.sav

# Run notebooks in order
jupyter notebook 01_data_loading_and_exploration.ipynb
```

Each notebook loads the cleaned pickle from the previous module. Run them in sequence from 01 through 06.

---

## Project Structure

```
the-last-40-million/
├── index.html                                    # Live dashboard
├── The_Last_40_Million_Olowu_Aduragbemi.pdf      # Findings report
├── 01_data_loading_and_exploration.ipynb
├── 02_inclusion_profile.ipynb
├── 03_barrier_analysis.ipynb
├── 04_hypothesis_testing.ipynb
├── 05_logistic_regression.ipynb
├── 06_naira_redesign_impact.ipynb
├── fig1_inclusion_overview.png
├── fig2_exclusion_by_demographics.png
├── fig3_exclusion_by_income.png
├── fig4_national_barriers.png
├── fig5_barriers_urban_rural.png
├── fig6_effect_sizes.png
└── fig7_forest_plot.png
```

---

## Contact

**Olowu Abraham Aduragbemi**
Data Scientist and Analyst — Lagos, Nigeria

- LinkedIn: [linkedin.com/in/eriioluwa](https://linkedin.com/in/eriioluwa)
- GitHub: [github.com/Ethminer001](https://github.com/Ethminer001)
- Portfolio: [ethminer001.github.io](https://ethminer001.github.io)
