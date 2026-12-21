import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
from pathlib import Path 
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT / "data/processed/bank_cleaned.csv")
REPORT_DIR=ROOT / "reports"
sns.set_theme(style="whitegrid")
print("dataset shape : ",df.shape)
print("dataset informations :")
print(df.info())
print("\n Statistical summary Information")
print(df.describe(include="all"))
plt.figure(figsize=(7,5))
sns.countplot(data =df,x="y")
plt.title("Subscription Distribution graph")
plt.savefig(REPORT_DIR / "target_distribution.png")
plt.show()
num_cols=df.select_dtypes(include="number").columns.tolist()
df[num_cols].hist(figsize=(14,18),bins=30)
plt.tight_layout()
plt.savefig(REPORT_DIR / "numerical_distribution.png")
plt.show()
plt.figure(figsize=(8,5))
sns.boxplot(data=df,x="y",y="age")
plt.title("Age distribution by Subscription  graph")
plt.savefig(REPORT_DIR / "age_vs_target.png")
plt.show()
plt.figure(figsize=(12,6))
sns.countplot(data =df,x="job",hue="y")
plt.title("Job vs Subscription Distribution graph")
plt.tight_layout()
plt.savefig(REPORT_DIR / "job_vs_target.png")
plt.show()

plt.figure(figsize=(12,8))
sns.heatmap(df.select_dtypes(include="number").corr() ,annot= True,cmap="plasma",fmt= ".2f")
plt.title("Coorelatio heat map ")
plt.tight_layout()
plt.savefig(REPORT_DIR / "correlation.png")
plt.show()
print("EDA completed")

