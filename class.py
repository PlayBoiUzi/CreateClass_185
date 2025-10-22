class PersegiPanjang:
    def _init_(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar
    
    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar
    
    def _str_(self):
        return f"Persegi Panjang, Panajang {self.panjang} cm, dan Lebar {self.lebar} cm"
    

try:
    panajng_input = int(input("Masukkan Panjang (cm):"))
    lebar_input = int(input("Masukkan Lebar (cm):"))

    pp = PersegiPanjang(panajng_input, lebar_input)
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm²")

except ValueError:
        print("Input harus berupa angka.")