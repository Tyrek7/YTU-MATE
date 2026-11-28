class BankaHesabi():
    def __init__(self,kisi,miktar=0,):
        self.hesap_sahibi = kisi
        self.bakiye = miktar
    def para_yatir(self,miktar):
        self.bakiye = self.bakiye + miktar
        print(f"Hesabınıza {miktar}TL eklendi.")
        print(f"Güncel Bakiye: {self.bakiye} \n")
    def para_cek(self,miktar):
        if self.bakiye > miktar:
            self.bakiye = self.bakiye - miktar
            print(f"Hesabınızdan {miktar}TL çekildi.")
            print(f"Güncel Bakiye: {self.bakiye} \n")
        else:
            print("Yetersiz Bakiye!")
            print(f"Güncel Bakiye: {self.bakiye} \n")
        


hesap = BankaHesabi("Arda Özdemir")
hesap.para_cek(1000)
hesap.para_yatir(10000)
hesap.para_cek(200)

