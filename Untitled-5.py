class PesertaWorkshop:
    def __init__(self, nama, nim, semester):
        self.nama = nama
        self.nim = nim
        self.semester = semester

    def cek_tiket(self):
        print(f"\n--- Data Pendaftar: {self.nama} ---")
        if self.semester <= 2:
            print("Status: Peserta Junior")
            print("Harga Tiket: Rp 15.000")
        else:
            print("Status: Peserta Senior")
            print("Harga Tiket: Rp 30.000")
        print("------------------------------")

print("=== Sistem Pendaftaran Workshop ===")

while True:
    input_nama = input("\nMasukkan Nama: ")
    input_nim = input("Masukkan NIM: ")
    input_semester = int(input("Masukkan Semester: "))

    pendaftar_baru = PesertaWorkshop(input_nama, input_nim, input_semester)
    
    pendaftar_baru.cek_tiket()

    lanjut = input("Ada pendaftar lagi? (y/selesai): ").lower()
    if lanjut == 'selesai':
        print("\nPendaftaran Ditutup. Terima kasih!")
        break