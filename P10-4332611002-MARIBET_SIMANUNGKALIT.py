# Nama Lengkap  : MARIBET SIMANUNGKALIT
# NIM           : 4332611002
# Kelas         : 1A MALAM

import hashlib
import os

PORT_BAHAYA = [21, 23, 3389]


#Fungsi untuk memuat data port
def muat_ports(nama):
    ports = []

    try:
        with open(nama, "r") as file:
            for baris in file:
                baris = baris.strip()
                if baris:
                    ports.append(int(baris))

    except FileNotFoundError:
        print(nama, "tidak ada, mulai dengan data kosong.")

    except ValueError:
        print("Data dalam berkas tidak valid.")

    return ports


#Fungsi cek port
def menu_cek_port():
    try:
        p = int(input("Masukkan port: "))

        if p in PORT_BAHAYA:
            print(p, "berisiko.")
        else:
            print(p, "aman.")

    except ValueError:
        print("Port harus berupa angka.")


#Fungsi hash teks
def menu_hash_teks():
    teks = input("Masukkan teks: ")
    hasil = hashlib.sha256(teks.encode()).hexdigest()
    print("SHA-256:", hasil)


#Fungsi hash berkas
def hash_berkas(nama):
    sha = hashlib.sha256()

    with open(nama, "rb") as file:
        for bagian in iter(lambda: file.read(4096), b""):
            sha.update(bagian)

    return sha.hexdigest()


#Fungsi cek integritas berkas
def menu_cek_integritas():
    nama = input("Nama berkas: ").strip()

    try:
        hash_sekarang = hash_berkas(nama)

    except FileNotFoundError:
        print(nama, "tidak ditemukan.")
        return

    nama_baseline = "baseline-" + os.path.basename(nama)

    if not os.path.exists(nama_baseline):
        with open(nama_baseline, "w") as file:
            file.write(hash_sekarang)

        print("Baseline disimpan ke", nama_baseline)

    else:
        with open(nama_baseline, "r") as file:
            hash_awal = file.read().strip()

        if hash_sekarang == hash_awal:
            print("AMAN:", nama, "tidak berubah.")
        else:
            print("PERINGATAN:", nama, "telah berubah.")


#Fungsi utama menu CLI
def main():
    ports = muat_ports("ports.txt")
    print("Data port dimuat:", ports)

    while True:
        print("\n===== TOOLKIT RKS =====")
        print("1. Cek port")
        print("2. Hash teks")
        print("3. Cek integritas berkas")
        print("0. Keluar")

        pilih = input("Pilih [1/2/3/0]: ").strip()

        if pilih == "1":
            menu_cek_port()

        elif pilih == "2":
            menu_hash_teks()

        elif pilih == "3":
            menu_cek_integritas()

        elif pilih == "0":
            print("Sampai jumpa!")
            break

        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
