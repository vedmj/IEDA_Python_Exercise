import pandas as pd

df1 = pd.read_csv("MOSFET_ID_VDS.csv")


print(df1.columns)
print(df1.shape)
print(df1.describe())
