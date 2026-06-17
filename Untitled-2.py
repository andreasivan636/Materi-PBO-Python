print("=== Sistem Evaluasi Kampus ===")
nama_mhs = input("Masukkan nama mahasiswa: ")
nilai_akhir = int(input("Masukkan nilai akhir (0-100): "))

print("\n--- Pengecekan Status ---")
if nilai_akhir >= 75:
    print(f"Selamat {nama_mhs}, Anda LULUS mata kuliah ini!")
elif nilai_akhir >= 50:
    print(f"Peringatan untuk {nama_mhs}: Anda harus ikut perbaikan (Remedial).")
else:
    print(f"Mohon maaf {nama_mhs}, Anda TIDAK LULUS.")