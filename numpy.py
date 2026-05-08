import numpy as numpy
import pandas as pandas
import matplotlib.pyplot as pyplot
import seaborn as sns

sns.set(style="whitegrid")
df = pd.read_csv("USA_housing.csv")

print("\nfirst 5 rows:")
print(df.head())

print("\ndataset info:")
print(df.info())

print("\nstatistical summary:")
print(df.describe())

print("\ncolom names:")
print(df.colums())

print("\ncreating pairplot...")
sns.pairplot(
    df.select_dtypes(include=[np.number]),
    diag_kind="kde"
)
plt.show()



