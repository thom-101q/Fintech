import edgar
import pandas as pd

def RevenueTicker(ID):
    revenue = {
        ID:       edgar.Company(Comp).income_statement(periods=3, as_dataframe=True).set_index("label").filter(like="FY").loc["Total Revenue"] / 1e9
    for Comp in ["ID"]
    }
    RevDat = pd.DataFrame(revenue).round(1)
    return print(RevDat)