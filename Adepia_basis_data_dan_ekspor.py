"""
basis_data_dan_ekspor.py
------------------------
Bagian 3: Pengelolaan Data Program (Struktur Data List & Dict) & Ekspor CSV.
Menggunakan struktur data dasar Python tanpa SQLite/OOP:
  - Pencarian, filter, urutan, statistik
  - Tambah, edit, hapus program
  - Autentikasi PIN pengelola dan verifikasi Lupa PIN
  - Ekspor hasil ke format CSV saja
"""

import csv

from Okta_data_dan_konfigurasi import (
    BIAYA_INPUT,
    DATA_FILE,
    DATA_PEMULIHAN_PIN,
    JENJANG_INPUT,
    KATEGORI_INPUT,
    KOLOM,
    PIN_AWAL,
    get_seed_programs,
)
from Luviana_keamanan_dan_validasi import (
    bersihkan_teks,
    nama_file_csv_aman,
    normalisasi_url,
    validasi_pilihan,
    validasi_tahun,
)


def buat_database():
    """Membuat struktur data penyimpanan program dan PIN di memori."""
    daftar_program = []
    nomor_id = 1
    for item in get_seed_programs():
        data_program = dict(item)
        data_program["id"] = nomor_id
        daftar_program.append(data_program)
        nomor_id += 1

    return {
        "programs": daftar_program,
        "next_id": nomor_id,
        "pin_admin": PIN_AWAL,
        "gagal_pin": 0,
    }


def ambil_statistik(db):
    """Menghitung ringkasan statistik program menggunakan perulangan."""
    total = len(db["programs"])
    beasiswa = 0
    pelatihan = 0
    gratis = 0
    per_tahun = {}

    for item in db["programs"]:
        if "beasiswa" in item["category"]:
            beasiswa += 1
        if "pelatihan" in item["category"]:
            pelatihan += 1
        if "gratis" in item["cost"]:
            gratis += 1

        tahun = item["deadline_year"]
        if tahun in per_tahun:
            per_tahun[tahun] += 1
        else:
            per_tahun[tahun] = 1

    per_tahun_urut = {}
    for tahun in sorted(per_tahun):
        per_tahun_urut[tahun] = per_tahun[tahun]

    return {
        "total": total,
        "beasiswa": beasiswa,
        "pelatihan": pelatihan,
        "gratis": gratis,
        "per_tahun": per_tahun_urut,
    }


def cek_pin_admin(db, pin):
    """Memeriksa kecocokan PIN pengelola."""
    if pin.strip() == db["pin_admin"]:
        db["gagal_pin"] = 0
        return True, "Autentikasi berhasil."

    db["gagal_pin"] += 1
    return False, f"PIN salah ({db['gagal_pin']}x gagal)."


def cek_data_pemulihan(nama, nim, tanggal_lahir):
    """Memeriksa data Lupa PIN secara persis (termasuk huruf kapital)."""
    return (
        nama == DATA_PEMULIHAN_PIN["nama"]
        and nim == DATA_PEMULIHAN_PIN["nim"]
        and tanggal_lahir == DATA_PEMULIHAN_PIN["tanggal_lahir"]
    )


def ubah_pin_admin(db, pin_baru):
    """Mengubah PIN pengelola (minimal 6 digit angka)."""
    p = pin_baru.strip()
    if len(p) < 6 or not p.isdigit():
        return False, "PIN harus angka minimal 6 digit."

    db["pin_admin"] = p
    db["gagal_pin"] = 0
    return True, "PIN pengelola berhasil diperbarui."


def ambil_program_by_id(db, pid):
    """Mencari satu program berdasarkan ID."""
    for item in db["programs"]:
        if item["id"] == pid:
            return item
    return None


def cari_program(db, keyword="", category="", level="", cost="", year=None, sort_by="deadline_year"):
    """Mencari dan mengurutkan program sesuai filter yang dimasukkan."""
    ok, kw = bersihkan_teks(keyword, 100, False, "Kata kunci")
    if not ok:
        return []
    kw = kw.lower()

    cat = category.strip().lower()
    lvl = level.strip().lower()
    cst = cost.strip().lower()

    hasil = []
    for item in db["programs"]:
        if kw:
            cocok_kw = (
                kw in item["title"].lower()
                or kw in item["provider"].lower()
                or kw in item["target_sdg4"].lower()
                or kw in item.get("description", "").lower()
                or kw in item["category"].lower()
            )
            if not cocok_kw:
                continue

        if cat and cat not in item["category"].lower():
            continue
        if lvl and lvl not in item["level"].lower():
            continue
        if cst and cst not in item["cost"].lower():
            continue
        if year is not None and item["deadline_year"] != year:
            continue

        hasil.append(item)

    if sort_by == "title":
        hasil.sort(key=lambda x: (x["title"].lower(), x["id"]))
    elif sort_by == "provider":
        hasil.sort(key=lambda x: (x["provider"].lower(), x["id"]))
    elif sort_by == "id":
        hasil.sort(key=lambda x: x["id"])
    else:
        hasil.sort(key=lambda x: (x["deadline_year"], x["id"]))

    return hasil


def _validasi_data_program(data):
    """Memvalidasi seluruh field program sebelum ditambah atau diperbarui."""
    ok, title = bersihkan_teks(data["title"], 150, False, "Judul")
    if not ok:
        return False, title
    if not title:
        return False, "Judul wajib diisi."

    ok, provider = bersihkan_teks(data["provider"], 120, False, "Penyelenggara")
    if not ok:
        return False, provider
    if not provider:
        return False, "Penyelenggara wajib diisi."

    ok, category = validasi_pilihan(data["category"], KATEGORI_INPUT, "Kategori")
    if not ok:
        return False, category

    ok, target_sdg4 = bersihkan_teks(data["target_sdg4"], 150, False, "Target SDG4")
    if not ok:
        return False, target_sdg4
    if not target_sdg4:
        return False, "Target SDG4 wajib diisi."

    ok, level = validasi_pilihan(data["level"], JENJANG_INPUT, "Jenjang")
    if not ok:
        return False, level

    ok, cost = validasi_pilihan(data["cost"], BIAYA_INPUT, "Skema Biaya")
    if not ok:
        return False, cost

    ok, deadline_year = validasi_tahun(data["deadline_year"])
    if not ok:
        return False, deadline_year

    ok, url = normalisasi_url(data["url"])
    if not ok:
        return False, url

    ok, description = bersihkan_teks(data["description"], 500, True, "Deskripsi")
    if not ok:
        return False, description

    return True, {
        "title": title,
        "provider": provider,
        "category": category,
        "target_sdg4": target_sdg4,
        "level": level,
        "cost": cost,
        "deadline_year": deadline_year,
        "url": url,
        "description": description,
    }


def simpan_data_ke_file(db):
    """Menyimpan daftar program terbaru ke SEED_PROGRAMS pada data_dan_konfigurasi.py."""
    with open(DATA_FILE, "r", encoding="utf-8") as file_data:
        isi_lama = file_data.read()

    penanda_awal = "SEED_PROGRAMS = ["
    penanda_akhir = "\n\ndef get_seed_programs():"

    posisi_awal = isi_lama.find(penanda_awal)
    posisi_akhir = isi_lama.find(penanda_akhir, posisi_awal)
    if posisi_awal == -1 or posisi_akhir == -1:
        return False, "Struktur SEED_PROGRAMS pada file data tidak ditemukan."

    bagian_sebelum = isi_lama[:posisi_awal]
    bagian_sesudah = isi_lama[posisi_akhir:]

    baris = ["SEED_PROGRAMS = ["]
    for item in db["programs"]:
        baris.append("    {")
        for kunci in KOLOM:
            nilai = item.get(kunci, "")
            baris.append(f"        {repr(kunci)}: {repr(nilai)},")
        baris.append("    },")
    baris.append("]")

    isi_baru = bagian_sebelum + "\n".join(baris) + bagian_sesudah
    with open(DATA_FILE, "w", encoding="utf-8") as file_data:
        file_data.write(isi_baru)

    return True, "File data berhasil diperbarui."


def tambah_program(db, data):
    """Menambahkan program baru ke list database lalu memperbarui file data."""
    ok, hasil = _validasi_data_program(data)
    if not ok:
        return False, hasil

    for item in db["programs"]:
        if item["title"].lower() == hasil["title"].lower():
            return False, "Judul program sudah terdaftar."

    hasil["id"] = db["next_id"]
    db["next_id"] += 1
    db["programs"].append(hasil)

    ok_simpan, pesan_simpan = simpan_data_ke_file(db)
    if not ok_simpan:
        db["programs"].pop()
        db["next_id"] -= 1
        return False, pesan_simpan

    return True, hasil["id"]


def edit_program(db, pid, data):
    """Memperbarui program yang sudah ada lalu memperbarui file data."""
    lama = ambil_program_by_id(db, pid)
    if lama is None:
        return False, f"Program dengan ID #{pid} tidak ditemukan."

    gabungan = {}
    kunci_list = (
        "title", "provider", "category", "target_sdg4",
        "level", "cost", "deadline_year", "url", "description",
    )
    for kunci in kunci_list:
        nilai_baru = str(data.get(kunci, "")).strip()
        if nilai_baru:
            gabungan[kunci] = nilai_baru
        else:
            gabungan[kunci] = str(lama[kunci])

    ok, hasil = _validasi_data_program(gabungan)
    if not ok:
        return False, hasil

    cadangan = dict(lama)
    for kunci in kunci_list:
        lama[kunci] = hasil[kunci]

    ok_simpan, pesan_simpan = simpan_data_ke_file(db)
    if not ok_simpan:
        for kunci in kunci_list:
            lama[kunci] = cadangan[kunci]
        return False, pesan_simpan

    return True, "Program berhasil diperbarui dan file data otomatis terupdate."


def hapus_program(db, pid):
    """Menghapus program berdasarkan ID lalu memperbarui file data."""
    for indeks in range(len(db["programs"])):
        if db["programs"][indeks]["id"] == pid:
            terhapus = db["programs"].pop(indeks)
            ok_simpan, _ = simpan_data_ke_file(db)
            if not ok_simpan:
                db["programs"].insert(indeks, terhapus)
                return False
            return True
    return False


def ekspor_csv(items, nama_file):
    """Mengekspor daftar program ke file CSV saja."""
    target = nama_file_csv_aman(nama_file)
    kolom_csv = [
        "id", "title", "provider", "category", "target_sdg4",
        "level", "cost", "deadline_year", "url", "description",
    ]
    with open(target, "w", encoding="utf-8", newline="") as file_csv:
        penulis = csv.DictWriter(file_csv, fieldnames=kolom_csv)
        penulis.writeheader()
        for row in items:
            baris = {}
            for k in kolom_csv:
                baris[k] = row.get(k, "")
            penulis.writerow(baris)

    return target
