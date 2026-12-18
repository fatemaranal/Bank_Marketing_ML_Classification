from ucimlrepo import fetch_ucirepo
import pandas as  pd 
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RAW_DIR=ROOT/"data" / "raw"
print("downloading marketing data set")
bank=fetch_ucirepo(id=222)

x=bank.data.features
y=bank.data.targets
df=pd.concat([x,y],axis=1)
output_path=RAW_DIR / "bank.csv"
df.to_csv(output_path,index=False)
print("dataset downloaded successfully")
print(f"Shape: {df.shape}")
print(df.head)
print(f"saved succssfully")
print(f"Saved to:{output_path}")


                 
