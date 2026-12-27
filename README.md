# The Last 40 Million

Who is left out of financial services in Nigeria, and why. An analysis of 26,930 adults in EFInA's Access to Financial Services in Nigeria 2023 survey.

[Dashboard](https://the-last-40-million.vercel.app) | [Report (PDF)](The_Last_40_Million_Olowu_Aduragbemi.pdf)

About 38 million adults (34.3%) have no formal financial service. Of these, 28.5 million (25.6%) use nothing at all, not even an informal savings group. This project looks mainly at that second group, which EFInA calls excluded.

## Correction, December 2026

I re-ran the whole project and found four mistakes in the first version (April 2026). Please use the figures on this page and not the earlier ones.

- The names of all six zones were wrong. "North Central" was really the North West, for example. I had typed the labels by hand. They now come from the survey file.
- The income bands were wrong for the same reason. The NGN 50,000 "threshold" came from that mistake, and I have removed it.
- 1,590 adults were counted as excluded although they use formal services other than a bank, such as microfinance banks or mobile money.
- The survey weights were loaded but not used.

| Adults excluded | First version | Corrected | EFInA's report |
|---|---|---|---|
| All adults | 33.6% | 25.6% | 26% |
| Rural | 46.5% | 37.9% | 37% |
| Urban | 23.1% | 16.4% | 17% |
| Women | 35.6% | 30.1% | 30% |
| Men | 31.4% | 20.9% | 21% |
| North West | 17.4% | 46.5% | 47% |
| North East | 27.5% | 42.2% | 38% |

The first version also said that gender stops mattering once other things are held equal. That does not hold up either (see below).

## Results

Percentages are weighted. Brackets show 95% intervals.

- Education has the strongest link with exclusion. 60.6% of adults with no education are excluded, against 1.6% at university level. With gender, area, zone and income held equal, their odds of exclusion are about 35 times as high (odds ratio 34.6 [21.4, 55.7]).
- Zone comes next. 46.5% are excluded in the North West and 42.2% in the North East, against 3.8% in the South West.
- Exclusion falls as income rises, from 56.9% of adults with no income to 5.7% of those on NGN 95,001 to 115,000 a month. There is no single cut-off.
- Money is the main reason people give. 55.8% of excluded adults name a lack of money, irregular income or no job. 13.4% say banks are too far away.
- Distance matters more in rural areas, where 17.0% name it against 7.8% in urban areas. "Not enough money" is close in both: 26.5% and 23.6%.
- Women are more often excluded than men, 30.1% against 20.9%. With other things held equal, the remaining difference is small and unsettled. The odds ratio is 1.19 [1.04, 1.36] with the survey weight, but between 1.03 and 1.15 when the weights are handled in other ways.
- 0.3% of adults who are excluded now say the 2023 naira redesign led them to start using a bank account or use it more. Among adults with a bank it was 51.1%.

## Limits

- This is one survey at one point in time. It shows which groups are excluded more often, not what causes it.
- A few respondents carry very large weights. One in Kogi has 100 times the average, so the North Central figure is the least certain (23.2% [17.9, 29.6]).
- The intervals treat enumeration areas as clusters and state by urban or rural as strata. That is my reading of the design from the file, not EFInA's published method.
- My North East figure is about 4 points above the one in EFInA's report. I have not found the reason.
- 701 of the 7,470 excluded respondents have no answer to the question on reasons, so they are not in those figures.
- The naira redesign answers are what people remember and report. Someone who is excluded now has no bank account by definition, so a low figure for that group is partly built in.

## Data

EFInA Access to Financial Services in Nigeria 2023 (A2F 2023), 28,392 respondents, obtained from EFInA under a research licence. The survey file is not in this repository and I cannot share it. Request it from [EFInA](https://efina.org.ng). The published figures I compare against are in EFInA's [2023 survey report](https://a2f.ng/wp-content/uploads/2024/07/A2F-2023-SURVEY-REPORT-1.pdf).

## Run it again

```bash
pip install pandas numpy scipy matplotlib pyreadstat reportlab jupyter
```

Put `A2F 2023 Revised dataset with Revised weights.sav` in this folder, run the six notebooks in any order, then run `python build_report.py` for the PDF.

## Files

| File | What it does |
|---|---|
| `survey_tools.py` | Loads the survey, takes the labels from it, and calculates weighted rates and the model |
| `01_data_loading_and_exploration.ipynb` | Defines who is excluded and checks the totals against EFInA's report |
| `02_inclusion_profile.ipynb` | Exclusion by zone, area, gender, education and income |
| `03_barrier_analysis.ipynb` | Reasons for not using a bank |
| `04_hypothesis_testing.ipynb` | Strength of each link |
| `05_logistic_regression.ipynb` | All characteristics together, and how firm the education and gender results are |
| `06_naira_redesign_impact.ipynb` | Reported changes during the naira redesign |
| `results/` | Every published figure, as totals only |
| `build_report.py` | Builds the PDF report from `results/` |
| `index.html` | The dashboard |

## Contact

Olowu Abraham Aduragbemi, Lagos, Nigeria. [LinkedIn](https://linkedin.com/in/eriioluwa), [GitHub](https://github.com/Ethminer001), [portfolio](https://ethminer001.github.io)
