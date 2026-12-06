import pandas as pd

urunler = pd.DataFrame({
"Meyve": ["Elma", "Muz", "Çilek", "Ananas"],
"Fiyat": [30, 45, 55, 70],
"Stok": [20, 15, 12, 8]
})

print("Ürün tablosu:")
print(urunler)
print("")
print("Fiyatı 40 TL'den fazla olanlar:")
print(urunler[urunler["Fiyat"] > 40])
print("")
