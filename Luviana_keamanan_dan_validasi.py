"""
keamanan_dan_validasi.py
------------------------
Bagian 2: Validasi & Normalisasi Input Sederhana.
Menggunakan tipe data dasar, percabangan, dan perulangan untuk membersihkan
teks, menormalisasi huruf kecil, memvalidasi pilihan/tahun/URL, dan
mengamankan nama file ekspor CSV.
"""

import os

from Okta_data_dan_konfigurasi import EXPORT_DIR


def bersihkan_teks(nilai, maks_panjang=150, boleh_baris_baru=False, nama_field="Input"):
    """Membersihkan spasi berlebih, karakter kontrol, dan membatasi panjang teks."""
    if type(nilai) is not str:
        return False, nama_field + " harus berupa teks."

    teks = nilai.strip()
    hasil = ""
    for ch in teks:
        if ch in "\r\n\t" and not boleh_baris_baru:
            hasil += " "
        elif ch.isprintable() or (boleh_baris_baru and ch == "\n"):
            hasil += ch

    while "  " in hasil and not boleh_baris_baru:
        hasil = hasil.replace("  ", " ")

    if len(hasil) > maks_panjang:
        return False, f"{nama_field} terlalu panjang (maks {maks_panjang} karakter)."

    return True, hasil


def validasi_pilihan(nilai, daftar_valid, nama_field):
    """Mengubah input ke huruf kecil dan memvalidasi terhadap daftar pilihan."""
    ok, teks = bersihkan_teks(nilai, 80, False, nama_field)
    if not ok:
        return False, teks

    teks_kecil = teks.lower()
    normal = teks_kecil.replace(" ", "_").replace("-", "_")
    while "__" in normal:
        normal = normal.replace("__", "_")

    if normal in daftar_valid:
        return True, normal
    if teks_kecil in daftar_valid:
        return True, teks_kecil

    opsi = ", ".join(sorted(daftar_valid))
    return False, f"{nama_field} '{teks_kecil}' tidak valid.\n     Pilihan: {opsi}"


def validasi_tahun(nilai_tahun):
    """Validasi tahun harus angka bulat antara 2024 sampai 2035."""
    teks = str(nilai_tahun).strip()
    if not teks.isdigit():
        return False, "Tahun harus berupa angka bulat."

    tahun = int(teks)
    if tahun < 2024 or tahun > 2035:
        return False, "Tahun harus antara 2024 dan 2035."

    return True, tahun


def normalisasi_url(nilai_url):
    """Mengubah skema dan domain URL ke huruf kecil sesuai syarat sistem."""
    ok, teks = bersihkan_teks(nilai_url, 300, False, "URL")
    if not ok:
        return False, teks

    kecil = teks.lower()
    if not (kecil.startswith("http://") or kecil.startswith("https://")):
        return False, "URL harus diawali http:// atau https://."

    bagian = teks.split("/", 3)
    if len(bagian) < 3 or not bagian[2]:
        return False, "URL tidak lengkap."

    skema = bagian[0].lower()
    domain = bagian[2].lower()
    if len(bagian) == 4:
        return True, f"{skema}//{domain}/{bagian[3]}"
    return True, f"{skema}//{domain}"


def nama_file_csv_aman(nama_file):
    """Mengamankan nama file ekspor agar hanya menghasilkan file .csv di folder exports."""
    nama_dasar = os.path.basename(nama_file.strip()).lower()
    bersih = ""
    karakter_valid = "abcdefghijklmnopqrstuvwxyz0123456789._-"
    for ch in nama_dasar:
        if ch in karakter_valid:
            bersih += ch
        else:
            bersih += "_"

    if not bersih or bersih.startswith("."):
        bersih = "hasil_sdg4.csv"
    elif "." in bersih:
        nama_tanpa_ext = bersih.rsplit(".", 1)[0]
        if not nama_tanpa_ext:
            nama_tanpa_ext = "hasil_sdg4"
        bersih = nama_tanpa_ext + ".csv"
    else:
        bersih = bersih + ".csv"

    os.makedirs(EXPORT_DIR, exist_ok=True)
    return os.path.join(EXPORT_DIR, bersih)
