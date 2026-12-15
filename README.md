# Forecasting Credit Spreads with Machine Learning (2019 IAQF)

## Authors
Hui Cai, Israel Diego, Yifei Lu, Rick (Yuankang) Xiong, Xinye Xu, Yuan Yin

Team Submartingale studied U.S. corporate bond credit-spread forecasts for the 2019 IAQF student competition. The [project guide to credit-spread forecasting](https://israeldi.github.io/projects/iaqf-2019-credit-spread-forecasting/) explains how the team evaluated spread levels and the direction of changes. It links to the original report and the archived source code.

## Original report and model code

Team Submartingale was one of five winners in the 2019 student competition. [University of Michigan Mathematics announcement (PDF, page 4)](https://lsa.umich.edu/content/dam/math-assets/math-document/continuum/ContinuUM%202019.pdf#page=4)

- [Original team report (PDF)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/IAQF_Umich_Report.pdf) compares Vasicek, random forest, Bayesian additive regression trees (BART), and long short-term memory (LSTM) models. Sections 3.3 and 3.4 explain BART and LSTM. Figure 17 reports error in the predicted spread level and accuracy for the direction of daily changes as separate measures.
- [Competition problem (PDF)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/IAQF%20Problem%202019.pdf) gives the original forecasting questions.
- [Credit-spread input preparation (Python)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/iaqf.py) shows how the team combined the market series, formed the yield spread, and built lagged features.
- [BART model experiment (R)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/BART.R) shows the train/test split, model fit, and directional comparison on the combined series.

### Saved BART inputs and predictions

Use these files to inspect the team's historical BART results without retraining the model.

- [Combined input and lagged features (CSV)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/combinedData.csv) contains the credit-spread series and its model inputs.
- [Saved training predictions (CSV)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/PRED_TRAIN_BART.csv) pairs observed and fitted spread levels for 3,700 training observations.
- [Saved test predictions (CSV)](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/PRED_TEST_BART.csv) pairs observed and predicted spread levels for 1,826 held-out observations.

To check the directional comparison in Figure 11 of the report, compare whether `REAL_TEST` and `PRED_TEST` increase between each pair of consecutive rows. With ties counted as no increase, the observed and predicted directions agree on 912 of 1,825 changes, about 50%.

### Run the saved-prediction exercise

Use the [Python exercise on saved credit-spread predictions](lessons/evaluate-bart/) to reproduce the directional score and compare historical level error and directional agreement with simple baselines. [Follow exercise updates in an Atom reader](https://github.com/israeldi/IAQF_Repo/commits/master/lessons/evaluate-bart.atom).

### MODEL LEARN WEB
https://machinelearningmastery.com/time-series-prediction-lstm-recurrent-neural-networks-python-keras/

### IAQF Report Link
https://www.overleaf.com/read/mcxctkktkwzy

### Leverage and Spread 

Main conclusion: <br />
The effect of future leverage is large, generally exceeding the effect of contemporaneous leverage to predict spread.

Contemporaneous leverage: 
1. Market value of debt / (Market value of debt + Market value of equity)
2. Book value of debt / Book value of debt and equity 

To investigate leverage prediction by investors, we construct 3 proxies for leverage changes, based on 3 theoretical perspectives on firm capital structure:
1. LEV(t+1), LEV(t), a vector of firm characteristics: lots of financial statement data), linear model; relies on the trade-off theory, 
2. FINDEFA, (cash dividends, net investment, working capital, net cash flow) relies on the pecking order theory, 
3. Dummy variable CRPOM: firms with a “plus or minus” credit rating (CRPOM = 1) more frequently choose equity over debt financing, ceteris paribus.derives from Kisgen’s (2006) hypothesis that firms close to the next higher rating (e.g., BBB+ is close to A–) prefer to avoid issuing new debt.

A vector of firm characteristics to predict LEV: <br />
EBIT TA is earnings before interest and taxes scaled by total assets, MB is the ratio of market-to-book value of assets, DEP TA is depreciation expense to total assets, lnTA is the natural log of total assets, FA TA is the ratio of fixed-to-total assets, R&D DUM is an indicator variable for whether the firm reports an R&D expenditure or not, R&D TA is R&D expenditures scaled by total assets, RATED is an indicator for whether the firm has rated debt, and IND MED is the median leverage for each firm’s industry.

![alt text](https://github.com/xinyexu/Enrollment-Workshop/blob/master/Leverage%20Expectations%20and%20Bond%20Credit%20Spreads.png)

Main model for spread: mixed linear modeld with quadratic term of LEV and dummy variable EXP INCR, <br />
EXP DECR (EXP INCR) equals unity when a firm’s (LEV∗j,t+1 − LEVj,t) is in the bottom (top) tercile for a given quarter. For the pecking order hypothesis, EXP DECR (EXP INCR) equals unity when a firm’s Et(FINDEFAj,t+1) is in the bottom (top) tercile for a given quarter.

Data: on the quarterly accounting data, <br />
Main reference: Leverage Expectations and Bond Credit Spreads.pdf
