import numpy as np
import pandas as pd


adimlar = np.array([8000, 12000, 6500, 10000, 15000, 4000, 9000])
gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

print(f"Haftalık toplam adım: {np.sum(adimlar)}")
print(f"Günlük adım ortalaması: {np.mean(adimlar)}")

adim_tablosu = pd.DataFrame({"Gün": gunler, "Adım Sayısı": adimlar})

print("10.000'den fazla adım atılan günler:")
print(adim_tablosu[adim_tablosu["Adım Sayısı"] > 10000])