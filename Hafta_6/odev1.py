import numpy as np
import pandas as pd

data = {
    "Musteri": ["Ahmet","Ayşe","Mahmut","Fatma","Ali"],
    "Yas": [25,np.nan,30,22,np.nan],
    "Harcama": [1200,850,np.nan,3000,1500]
}

df = pd.DataFrame(data)
print(df,"\n")

print(f"Eksik Değerler: \n{df.isnull().sum()}\n")

df_filled = df.fillna({"Yas": round(df["Yas"].mean()), "Harcama": round(df["Harcama"].median())})

df_filled["Yas"] = df_filled["Yas"].astype(int)
df_filled["Harcama"] = df_filled["Harcama"].astype(int)

print(df_filled,"\n")
