import pandas as pd 
from itertools import combinations
from statsmodels.tsa.stattools import coint
import os 
# functionalize later, save candidates to data/candidates.csv

pThreshold = 0.5
direct = os.getcwd()
prices = pd.read_csv("data/prices.csv", index_col=0, parse_dates=True)
pairs = list(combinations(prices.columns, 2))
print(pairs)
results = []

for x,y in pairs:
    score, pvalue, _ = coint(prices[x],prices[y])
    results.append({
    "asset_1": x,
    "asset_2": y,
    "pvalue": pvalue
    })

results_df = pd.DataFrame(results)
candidates = results_df[results_df["pvalue"] < pThreshold]
candidates = candidates.sort_values("pvalue")
candidates.to_csv(os.path.join(direct, "data/candidates.csv"), index=False)