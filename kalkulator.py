print("=" * 55)
print(" KALKULATOR STATISTIK SEDERHANA ".center(55, "="))
print("=" * 55)

data_input = input("Masukkan daftar angka (pisahkan dengan koma): ")

angka_list = []
for item in data_input.split(","):
    try:
        angka = float(item.strip())
        angka_list.append(angka)
    except ValueError:
        print(f"'{item.strip()}' diabaikan karena bukan angka.")

print("-" * 55)

if len(angka_list) == 0:
    print("Tidak ada data yang valid untuk dihitung.")
else:
    jumlah = len(angka_list)
    total = sum(angka_list)
    rata = total / jumlah
    maksimum = max(angka_list)
    minimum = min(angka_list)

    genap = 0
    ganjil = 0
    for angka in angka_list:
        if angka % 2 == 0:
            genap += 1
        else:
            ganjil += 1

    print("HASIL PERHITUNGAN STATISTIK".center(55))
    print("=" * 55)
    print(f"Jumlah angka        : {jumlah}")
    print(f"Total nilai        : {total}")
    print(f"Nilai rata-rata    : {rata}")
    print(f"Nilai maksimum     : {maksimum}")
    print(f"Nilai minimum      : {minimum}")
    print(f"Banyak angka genap : {genap}")
    print(f"Banyak angka ganjil: {ganjil}")
    print("=" * 55)