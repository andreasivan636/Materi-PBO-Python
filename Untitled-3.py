print("\n=== Pengecekan Nilai Sekelas ===")
daftar_nilai = [85, 45, 78, 90, 60]

print("Daftar kelulusan:")
for nilai in daftar_nilai:
    if nilai >= 75:
        print(f"Nilai {nilai}: Lulus")
    else:
        print(f"Nilai {nilai}: Tidak Lulus")