import numpy as np
import matplotlib.pyplot as plt

hafta = np.array(["Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi","Pazar"])
sıcaklık = np.array([5,12,25,0,17,20,3])

plt.figure(figsize=(8,4))
plt.plot(hafta, sıcaklık, color="red", marker="o")
plt.title("Haftalık Sıcaklık Değişimi")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık (°C)")
plt.tight_layout()
plt.show()