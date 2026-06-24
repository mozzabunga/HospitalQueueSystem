# ============================================================
# FINAL PROJECT UAS
# SISTEM ANTRIAN RUMAH SAKIT
#
# Struktur Data:
# 1. Hash Map (Dictionary)
# 2. Queue (deque)
# 3. Stack (list)
#
# Algoritma:
# 1. Quick Sort
# 2. Binary Search
#
# Database:
# CSV File
#
# Author: Nama Kamu
# ============================================================

import csv
import os
from collections import deque
from datetime import datetime

# ============================================================
# FILE DATABASE
# ============================================================

PASIEN_FILE = "pasien.csv"
ANTRIAN_FILE = "antrian.csv"
RIWAYAT_FILE = "riwayat.csv"

# ============================================================
# INISIALISASI DATABASE
# ============================================================

def init_database():

    if not os.path.exists(PASIEN_FILE):
        with open(
            PASIEN_FILE,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "id",
                "nama",
                "umur",
                "jk",
                "keluhan"
            ])

    if not os.path.exists(ANTRIAN_FILE):
        with open(
            ANTRIAN_FILE,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "id_pasien"
            ])

    if not os.path.exists(RIWAYAT_FILE):
        with open(
            RIWAYAT_FILE,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "id_pasien",
                "nama",
                "tanggal"
            ])

# ============================================================
# LOAD DATA PASIEN
# HASH MAP (DICTIONARY)
# ============================================================

def load_pasien():

    pasien = {}

    with open(
        PASIEN_FILE,
        mode="r",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            pasien[row["id"]] = {

                "nama": row["nama"],

                "umur": int(row["umur"]),

                "jk": row["jk"],

                "keluhan": row["keluhan"]
            }

    return pasien

# ============================================================
# SIMPAN DATA PASIEN
# ============================================================

def save_pasien(data_pasien):

    with open(
        PASIEN_FILE,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "id",
            "nama",
            "umur",
            "jk",
            "keluhan"
        ])

        for id_pasien, info in data_pasien.items():

            writer.writerow([

                id_pasien,

                info["nama"],

                info["umur"],

                info["jk"],

                info["keluhan"]

            ])

# ============================================================
# AUTO GENERATE ID PASIEN
# P001, P002, P003 ...
# ============================================================

def generate_id_pasien():

    pasien = load_pasien()

    if len(pasien) == 0:
        return "P001"

    nomor_terbesar = 0

    for id_pasien in pasien.keys():

        nomor = int(
            id_pasien.replace("P", "")
        )

        if nomor > nomor_terbesar:
            nomor_terbesar = nomor

    nomor_baru = nomor_terbesar + 1

    return f"P{nomor_baru:03d}"

# ============================================================
# VALIDASI INPUT UMUR
# ============================================================

def input_umur():

    while True:

        try:

            umur = int(
                input("Umur : ")
            )

            if umur <= 0:
                print("Umur harus lebih dari 0")
                continue

            return umur

        except ValueError:

            print("Masukkan angka!")

# ============================================================
# VALIDASI JENIS KELAMIN
# ============================================================

def input_jk():

    while True:

        jk = input(
            "Jenis Kelamin (L/P) : "
        ).upper()

        if jk in ["L", "P"]:
            return jk

        print(
            "Masukkan L atau P!"
        )

# ============================================================
# CREATE PASIEN
# ============================================================

def tambah_pasien():

    pasien = load_pasien()

    print("\n=== TAMBAH PASIEN ===")

    id_pasien = generate_id_pasien()

    print(
        f"ID Pasien Otomatis : {id_pasien}"
    )

    nama = input(
        "Nama Pasien : "
    ).title()

    umur = input_umur()

    jk = input_jk()

    keluhan = input(
        "Keluhan : "
    )

    pasien[id_pasien] = {

        "nama": nama,

        "umur": umur,

        "jk": jk,

        "keluhan": keluhan

    }

    save_pasien(pasien)

    print(
        "\nData pasien berhasil ditambahkan."
    )

# ============================================================
# READ PASIEN
# ============================================================

def tampilkan_pasien():

    pasien = load_pasien()

    print(
        "\n===== DATA PASIEN ====="
    )

    if len(pasien) == 0:

        print(
            "Belum ada data pasien."
        )

        return

    print("-" * 75)

    print(
        f"{'ID':<10}"
        f"{'Nama':<20}"
        f"{'Umur':<10}"
        f"{'JK':<10}"
        f"{'Keluhan'}"
    )

    print("-" * 75)

    for id_pasien, info in pasien.items():

        print(
            f"{id_pasien:<10}"
            f"{info['nama']:<20}"
            f"{info['umur']:<10}"
            f"{info['jk']:<10}"
            f"{info['keluhan']}"
        )

    print("-" * 75)

    print(
        f"Total Pasien : {len(pasien)}"
    )

    # ============================================================
# UPDATE PASIEN
# ============================================================

def update_pasien():

    pasien = load_pasien()

    print("\n===== UPDATE PASIEN =====")

    id_pasien = input(
        "Masukkan ID Pasien : "
    ).upper()

    if id_pasien not in pasien:

        print(
            "Pasien tidak ditemukan!"
        )

        return

    print("\nData Lama")

    print(
        f"Nama     : {pasien[id_pasien]['nama']}"
    )

    print(
        f"Umur     : {pasien[id_pasien]['umur']}"
    )

    print(
        f"JK       : {pasien[id_pasien]['jk']}"
    )

    print(
        f"Keluhan  : {pasien[id_pasien]['keluhan']}"
    )

    print(
        "\nKosongkan jika tidak ingin mengubah."
    )

    nama = input(
        "Nama Baru : "
    )

    umur = input(
        "Umur Baru : "
    )

    jk = input(
        "JK Baru (L/P) : "
    ).upper()

    keluhan = input(
        "Keluhan Baru : "
    )

    if nama != "":
        pasien[id_pasien]["nama"] = nama.title()

    if umur != "":

        try:
            pasien[id_pasien]["umur"] = int(umur)
        except ValueError:
            print("Umur tidak valid.")

    if jk in ["L", "P"]:
        pasien[id_pasien]["jk"] = jk

    if keluhan != "":
        pasien[id_pasien]["keluhan"] = keluhan

    save_pasien(pasien)

    print(
        "\nData berhasil diperbarui."
    )

# ============================================================
# DELETE PASIEN
# ============================================================

def hapus_pasien():

    pasien = load_pasien()

    print(
        "\n===== HAPUS PASIEN ====="
    )

    id_pasien = input(
        "Masukkan ID Pasien : "
    ).upper()

    if id_pasien not in pasien:

        print(
            "Pasien tidak ditemukan."
        )

        return

    konfirmasi = input(
        f"Yakin hapus {id_pasien}? (Y/T) : "
    ).upper()

    if konfirmasi == "Y":

        del pasien[id_pasien]

        save_pasien(pasien)

        print(
            "Data berhasil dihapus."
        )

    else:

        print(
            "Penghapusan dibatalkan."
        )

# ============================================================
# QUICK SORT
# ============================================================

def quick_sort(data, key):

    if len(data) <= 1:
        return data

    pivot = data[0]

    kiri = []

    kanan = []

    for item in data[1:]:

        if item[1][key] <= pivot[1][key]:
            kiri.append(item)
        else:
            kanan.append(item)

    return (
        quick_sort(kiri, key)
        + [pivot]
        + quick_sort(kanan, key)
    )

# ============================================================
# MENU SORTING
# ============================================================

def sorting_pasien():

    pasien = load_pasien()

    if len(pasien) == 0:

        print(
            "Belum ada data."
        )

        return

    print(
        "\n===== SORTING PASIEN ====="
    )

    print("1. Nama A-Z")
    print("2. Umur Termuda")

    pilihan = input(
        "Pilih : "
    )

    data = list(
        pasien.items()
    )

    if pilihan == "1":

        hasil = quick_sort(
            data,
            "nama"
        )

    elif pilihan == "2":

        hasil = quick_sort(
            data,
            "umur"
        )

    else:

        print(
            "Pilihan tidak valid."
        )

        return

    print(
        "\n===== HASIL SORTING ====="
    )

    print("-" * 75)

    for id_pasien, info in hasil:

        print(
            f"{id_pasien:<10}"
            f"{info['nama']:<20}"
            f"{info['umur']:<10}"
            f"{info['jk']:<10}"
            f"{info['keluhan']}"
        )

# ============================================================
# BINARY SEARCH
# ============================================================

def binary_search(data, target):

    low = 0

    high = len(data) - 1

    while low <= high:

        mid = (low + high) // 2

        nama_mid = (
            data[mid][1]["nama"]
            .lower()
        )

        if nama_mid == target:

            return data[mid]

        elif nama_mid < target:

            low = mid + 1

        else:

            high = mid - 1

    return None

# ============================================================
# SEARCH PASIEN
# ============================================================

def cari_pasien():

    pasien = load_pasien()

    if len(pasien) == 0:

        print(
            "Belum ada data pasien."
        )

        return

    nama_cari = input(
        "\nMasukkan Nama Pasien : "
    ).lower()

    data = list(
        pasien.items()
    )

    data = quick_sort(
        data,
        "nama"
    )

    hasil = binary_search(
        data,
        nama_cari
    )

    if hasil is None:

        print(
            "Pasien tidak ditemukan."
        )

        return

    id_pasien, info = hasil

    print(
        "\n===== DATA DITEMUKAN ====="
    )

    print(
        f"ID       : {id_pasien}"
    )

    print(
        f"Nama     : {info['nama']}"
    )

    print(
        f"Umur     : {info['umur']}"
    )

    print(
        f"JK       : {info['jk']}"
    )

    print(
        f"Keluhan  : {info['keluhan']}"
    )

    # ============================================================
# QUEUE (ANTRIAN PASIEN)
# ============================================================

def load_antrian():

    queue = deque()

    with open(
        ANTRIAN_FILE,
        mode="r",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            queue.append(
                row["id_pasien"]
            )

    return queue

# ============================================================
# SAVE ANTRIAN
# ============================================================

def save_antrian(queue):

    with open(
        ANTRIAN_FILE,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "id_pasien"
        ])

        for item in queue:

            writer.writerow([
                item
            ])

# ============================================================
# TAMBAH KE ANTRIAN
# ============================================================

def tambah_antrian():

    pasien = load_pasien()

    queue = load_antrian()

    print(
        "\n===== TAMBAH ANTRIAN ====="
    )

    id_pasien = input(
        "Masukkan ID Pasien : "
    ).upper()

    if id_pasien not in pasien:

        print(
            "Pasien tidak ditemukan."
        )

        return

    if id_pasien in queue:

        print(
            "Pasien sudah berada dalam antrian."
        )

        return

    queue.append(
        id_pasien
    )

    save_antrian(queue)

    print(
        f"{id_pasien} berhasil masuk antrian."
    )

# ============================================================
# LIHAT ANTRIAN
# ============================================================

def lihat_antrian():

    pasien = load_pasien()

    queue = load_antrian()

    print(
        "\n===== DAFTAR ANTRIAN ====="
    )

    if len(queue) == 0:

        print(
            "Antrian kosong."
        )

        return

    nomor = 1

    for id_pasien in queue:

        nama = pasien[id_pasien]["nama"]

        print(
            f"{nomor}. "
            f"{id_pasien} - "
            f"{nama}"
        )

        nomor += 1

# ============================================================
# SIMPAN RIWAYAT
# ============================================================

def simpan_riwayat(
    id_pasien,
    nama
):

    with open(
        RIWAYAT_FILE,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            id_pasien,

            nama,

            datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )

        ])

# ============================================================
# PANGGIL PASIEN
# FIFO (QUEUE)
# ============================================================

def panggil_pasien():

    pasien = load_pasien()

    queue = load_antrian()

    if len(queue) == 0:

        print(
            "Antrian kosong."
        )

        return

    id_pasien = queue.popleft()

    save_antrian(queue)

    nama = pasien[id_pasien]["nama"]

    simpan_riwayat(
        id_pasien,
        nama
    )

    print(
        "\n===== PASIEN DIPANGGIL ====="
    )

    print(
        f"ID   : {id_pasien}"
    )

    print(
        f"Nama : {nama}"
    )

# ============================================================
# STACK RIWAYAT
# ============================================================

def load_riwayat():

    stack = []

    with open(
        RIWAYAT_FILE,
        mode="r",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            stack.append(row)

    return stack

# ============================================================
# LIHAT RIWAYAT
# LIFO (STACK)
# ============================================================

def lihat_riwayat():

    stack = load_riwayat()

    print(
        "\n===== RIWAYAT PEMERIKSAAN ====="
    )

    if len(stack) == 0:

        print(
            "Belum ada riwayat."
        )

        return

    nomor = 1

    while stack:

        data = stack.pop()

        print(
            f"{nomor}. "
            f"{data['id_pasien']} - "
            f"{data['nama']} - "
            f"{data['tanggal']}"
        )

        nomor += 1

        # ============================================================
# STATISTIK PASIEN
# ============================================================

def statistik_pasien():

    pasien = load_pasien()

    print(
        "\n===== STATISTIK PASIEN ====="
    )

    if len(pasien) == 0:

        print(
            "Belum ada data pasien."
        )

        return

    total_pasien = len(pasien)

    total_laki = 0
    total_perempuan = 0

    total_umur = 0

    statistik_keluhan = {}

    for info in pasien.values():

        total_umur += info["umur"]

        if info["jk"] == "L":
            total_laki += 1
        else:
            total_perempuan += 1

        keluhan = info["keluhan"]

        statistik_keluhan[keluhan] = (
            statistik_keluhan.get(
                keluhan,
                0
            ) + 1
        )

    rata_rata_umur = (
        total_umur / total_pasien
    )

    print(
        f"Total Pasien      : {total_pasien}"
    )

    print(
        f"Laki-Laki         : {total_laki}"
    )

    print(
        f"Perempuan         : {total_perempuan}"
    )

    print(
        f"Rata-rata Umur    : {rata_rata_umur:.2f}"
    )

    print(
        "\nKeluhan Terbanyak:"
    )

    urut_keluhan = sorted(
        statistik_keluhan.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for keluhan, jumlah in urut_keluhan:

        print(
            f"- {keluhan} : {jumlah}"
        )

# ============================================================
# MENU UTAMA
# ============================================================

def tampilkan_menu():

    print("\n")
    print("=" * 55)
    print(" SISTEM ANTRIAN RUMAH SAKIT ".center(55))
    print("=" * 55)

    print("1. Tambah Pasien")
    print("2. Tampilkan Semua Pasien")
    print("3. Update Pasien")
    print("4. Hapus Pasien")
    print("5. Cari Pasien (Binary Search)")
    print("6. Urutkan Pasien (Quick Sort)")
    print("7. Tambah ke Antrian")
    print("8. Lihat Antrian")
    print("9. Panggil Pasien Berikutnya")
    print("10. Lihat Riwayat Pemeriksaan")
    print("11. Statistik Pasien")
    print("0. Keluar")

# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    init_database()

    while True:

        tampilkan_menu()

        pilihan = input(
            "\nPilih Menu : "
        )

        if pilihan == "1":

            tambah_pasien()

        elif pilihan == "2":

            tampilkan_pasien()

        elif pilihan == "3":

            update_pasien()

        elif pilihan == "4":

            hapus_pasien()

        elif pilihan == "5":

            cari_pasien()

        elif pilihan == "6":

            sorting_pasien()

        elif pilihan == "7":

            tambah_antrian()

        elif pilihan == "8":

            lihat_antrian()

        elif pilihan == "9":

            panggil_pasien()

        elif pilihan == "10":

            lihat_riwayat()

        elif pilihan == "11":

            statistik_pasien()

        elif pilihan == "0":

            print(
                "\nTerima kasih telah menggunakan sistem."
            )

            break

        else:

            print(
                "Pilihan tidak tersedia."
            )

# ============================================================
# PROGRAM DIMULAI DI SINI
# ============================================================

if __name__ == "__main__":
    main()