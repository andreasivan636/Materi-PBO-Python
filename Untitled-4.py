class Mahasiswa:
    def __init__(self, nama, nim, nilai):
        self.nama = nama
        self.nim = nim
        self.nilai = nilai

    def cek_kelulusan(self):
        print(f"\nMengecek data {self.nama} ({self.nim})...")
        if self.nilai >= 75:
            print("Status: LULUS")
        else:
            print("Status: TIDAK LULUS")

mhs1 = Mahasiswa("Andi", "146001", 85)
mhs2 = Mahasiswa("Budi", "146002", 60)

mhs1.cek_kelulusan()
mhs2.cek_kelulusan()