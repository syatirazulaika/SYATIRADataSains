data_mahasiswa = {}  

while True:
    print("=" * 50)
    print(" SISTEM PENDAFTARAN MAHASISWA BARU ".center(50, "="))
    print("=" * 50)
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa berdasarkan NIM")
    print("4. Hapus Mahasiswa berdasarkan NIM")
    print("5. Keluar")
    print("=" * 50)

    pilihan = input("Pilih menu (1-5): ")
    print("-" * 50)

    if pilihan == "1":
        print("TAMBAH DATA MAHASISWA".center(50))
        print("-" * 50)
        nim = input("Masukkan NIM   : ")

        if nim in data_mahasiswa:
            print("NIM sudah terdaftar!\n")
        else:
            nama = input("Masukkan Nama  : ")
            prodi = input("Masukkan Prodi : ")
            ipk = input("Masukkan IPK   : ")

            data_mahasiswa[nim] = {"Nama": nama, "Prodi": prodi, "IPK": ipk}
            print("\nData mahasiswa berhasil ditambahkan!\n")

    elif pilihan == "2":
        print("DAFTAR SELURUH MAHASISWA".center(50))
        print("=" * 50)
        if len(data_mahasiswa) == 0:
            print("Belum ada data mahasiswa.\n")
        else:
            print(f"{'NIM':<12} | {'Nama':<20} | {'Prodi':<10} | {'IPK':<5}")
            print("-" * 50)
            for nim, info in data_mahasiswa.items():
                print(f"{nim:<12} | {info['Nama']:<20} | {info['Prodi']:<10} | {info['IPK']:<5}")
            print("=" * 50 + "\n")

    elif pilihan == "3":
        print("CARI MAHASISWA BERDASARKAN NIM".center(50))
        print("-" * 50)
        nim_cari = input("Masukkan NIM yang dicari: ")
        if nim_cari in data_mahasiswa:
            data = data_mahasiswa[nim_cari]
            print("\nData ditemukan!")
            print("=" * 40)
            print(f"NIM   : {nim_cari}")
            print(f"Nama  : {data['Nama']}")
            print(f"Prodi : {data['Prodi']}")
            print(f"IPK   : {data['IPK']}")
            print("=" * 40 + "\n")
        else:
            print("Data mahasiswa tidak ditemukan!\n")

    elif pilihan == "4":
        print("HAPUS DATA MAHASISWA".center(50))
        print("-" * 50)
        nim_hapus = input("Masukkan NIM yang akan dihapus: ")
        if nim_hapus in data_mahasiswa:
            del data_mahasiswa[nim_hapus]
            print("Data berhasil dihapus!\n")
        else:
            print("NIM tidak ditemukan!\n")

    elif pilihan == "5":
        print("=" * 50)
        print("Terima kasih telah menggunakan program ini!".center(50))
        print("Sampai jumpa!".center(50))
        print("=" * 50)
        break

    else:
        print("Pilihan tidak valid, coba lagi.\n")
