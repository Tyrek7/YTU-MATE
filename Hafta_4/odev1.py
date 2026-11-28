class Araba():
    def __init__(self,Marka,Model,Yil):
        self.marka = Marka
        self.model = Model
        self.yil = Yil
    def bigi_ver(self):
        print(f"""
Marka = {self.marka}
Model = {self.model}
Yıl = {self.yil}
""")

araba1 = Araba("Honda","Civic",2019)
araba2 = Araba("Mercedes-Benz","C200",2021)

araba1.bigi_ver()
araba2.bigi_ver()