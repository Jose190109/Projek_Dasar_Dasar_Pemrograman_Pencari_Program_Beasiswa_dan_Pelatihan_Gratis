"""
menu_dan_utama.py
-----------------
Bagian 5: Menu Interaktif Pengguna, Mode Pengelola, & Aplikasi Utama.
Menggunakan tipe data, struktur data (list, dict, set), percabangan,
dan perulangan dasar Python.
"""

import sys

sys.dont_write_bytecode = True

from Adepia_basis_data_dan_ekspor import (
    ambil_program_by_id,
    ambil_statistik,
    buat_database,
    cari_program,
    cek_data_pemulihan,
    cek_pin_admin,
    edit_program,
    ekspor_csv,
    hapus_program,
    tambah_program,
    ubah_pin_admin,
)
from Okta_data_dan_konfigurasi import (
    BIAYA_INPUT,
    JENJANG_INPUT,
    KATEGORI_INPUT,
    LEBAR,
)
from Luviana_keamanan_dan_validasi import validasi_tahun
from Rasyid_tampilan_terminal import (
    cetak_detail,
    cetak_header_utama,
    cetak_program,
    cetak_statistik,
    error,
    garis,
    info,
    section,
    tanya,
)


def _validasi_filter_parsial(nilai, allowlist, nama_field):
    """Mengecek apakah input filter cocok dengan salah satu opsi valid."""
    bersih = nilai.strip().lower()
    if not bersih:
        return True, ""

    normal = bersih.replace(" ", "_").replace("-", "_")
    while "__" in normal:
        normal = normal.replace("__", "_")

    for item in allowlist:
        if normal in item:
            return True, normal
        if bersih in item:
            return True, bersih

    opsi = ", ".join(sorted(allowlist))
    return False, f"{nama_field} '{bersih}' tidak dikenali.\n     Pilihan valid: {opsi}"


def menu_lihat(db):
    """Menu 1: Lihat semua program dengan opsi urutan."""
    section("LIHAT SEMUA PROGRAM")
    print("  Urutkan berdasarkan:")
    print("  [1] Tahun Batas  [2] Judul A-Z  [3] Penyelenggara  [4] ID")
    pilih = tanya("Urutan (Enter = tahun batas)", lower=True)

    sort_map = {
        "": "deadline_year",
        "1": "deadline_year",
        "2": "title",
        "3": "provider",
        "4": "id",
    }
    if pilih not in sort_map:
        error(f"Pilihan urutan '{pilih}' tidak valid. Masukkan angka 1-4 atau tekan Enter.")
        return False, []

    hasil = cari_program(db, sort_by=sort_map[pilih])
    cetak_program(hasil)
    return True, hasil


def menu_cari(db):
    """Menu 2: Pencarian dan filter multikriteria."""
    section("CARI & FILTER PROGRAM")
    print("  (Kosongkan field untuk melewati filter tersebut)\n")

    keyword = tanya("Kata kunci (judul/penyedia/deskripsi)", lower=True)

    ok_kat, category = _validasi_filter_parsial(
        tanya("Kategori  (beasiswa / pelatihan / beasiswa_dan_pelatihan)", lower=True),
        KATEGORI_INPUT,
        "Kategori",
    )
    if not ok_kat:
        error(category)
        return []

    ok_jen, level = _validasi_filter_parsial(
        tanya("Jenjang   (sma_smk / s1 / s2_s3 / d3_d4_s1 / umum_vokasi)", lower=True),
        JENJANG_INPUT,
        "Jenjang",
    )
    if not ok_jen:
        error(level)
        return []

    ok_bia, cost = _validasi_filter_parsial(
        tanya("Biaya     (gratis / bersyarat / uang_saku)", lower=True),
        BIAYA_INPUT,
        "Skema biaya",
    )
    if not ok_bia:
        error(cost)
        return []

    year_str = tanya("Tahun batas (misal 2026, kosongkan=semua)")
    year_val = None
    if year_str:
        ok_thn, hasil_thn = validasi_tahun(year_str)
        if not ok_thn:
            error(hasil_thn)
            return []
        year_val = hasil_thn

    hasil = cari_program(
        db,
        keyword=keyword,
        category=category,
        level=level,
        cost=cost,
        year=year_val,
    )
    cetak_program(hasil)
    return hasil


def menu_detail(db):
    """Menu 3: Lihat detail satu program berdasarkan ID."""
    section("LIHAT DETAIL PROGRAM")
    pid_str = tanya("Masukkan ID program")
    if not pid_str.isdigit() or int(pid_str) <= 0:
        error("ID program harus berupa angka bulat positif (contoh: 1).")
        return

    pid = int(pid_str)
    item = ambil_program_by_id(db, pid)
    if item is None:
        error(f"Program dengan ID #{pid} tidak ditemukan. Periksa daftar ID pada menu [1] atau [2].")
        return

    cetak_detail(item)


def menu_ekspor(last_results):
    """Menu 4: Ekspor hasil pencarian ke file CSV saja."""
    section("EKSPOR DATA CSV")
    if not last_results:
        error("Belum ada hasil pencarian untuk diekspor. Jalankan menu [1] atau [2] terlebih dahulu.")
        return

    print(f"  Data yang akan diekspor: {len(last_results)} program\n")
    fname = tanya("Nama file CSV (contoh: program_sdg4.csv)", lower=True)
    if not fname:
        error("Nama file CSV wajib diisi (contoh: program_sdg4.csv).")
        return

    path_hasil = ekspor_csv(last_results, fname)
    info(f"Berhasil disimpan di: {path_hasil}")


def admin_tambah(db):
    """Sub-menu admin: Tambah program baru."""
    section("TAMBAH PROGRAM BARU")
    print(f"  Kategori   : {', '.join(sorted(KATEGORI_INPUT))}")
    print(f"  Jenjang    : {', '.join(sorted(JENJANG_INPUT))}")
    print(f"  Skema Biaya: {', '.join(sorted(BIAYA_INPUT))}\n")

    data = {
        "title": tanya("Judul program"),
        "provider": tanya("Penyelenggara"),
        "category": tanya("Kategori", lower=True),
        "target_sdg4": tanya("Target SDG 4 (cth: Target 4.4 Keterampilan Teknis)"),
        "level": tanya("Jenjang/Sasaran", lower=True),
        "cost": tanya("Skema biaya", lower=True),
        "deadline_year": tanya("Tahun batas (2024-2035)"),
        "url": tanya("URL resmi (https://...)"),
        "description": tanya("Deskripsi singkat"),
    }
    ok, hasil = tambah_program(db, data)
    if ok:
        info(f"Program berhasil ditambahkan! ID baru: #{hasil} (file data otomatis terupdate).")
    else:
        error(hasil)


def admin_edit(db):
    """Sub-menu admin: Edit program yang sudah ada."""
    section("EDIT PROGRAM")
    pid_str = tanya("ID program yang ingin diedit")
    if not pid_str.isdigit() or int(pid_str) <= 0:
        error("ID program harus berupa angka bulat positif.")
        return

    pid = int(pid_str)
    item = ambil_program_by_id(db, pid)
    if item is None:
        error(f"Program dengan ID #{pid} tidak ditemukan.")
        return

    cetak_detail(item)
    print("\n  " + garis("-"))
    print("  Tekan Enter pada field yang TIDAK ingin diubah.\n")

    data = {
        "title": tanya(f"Judul        [{item['title'][:40]}]"),
        "provider": tanya(f"Penyedia     [{item['provider'][:40]}]"),
        "category": tanya(f"Kategori     [{item['category']}]", lower=True),
        "target_sdg4": tanya(f"Target SDG4  [{item['target_sdg4'][:40]}]"),
        "level": tanya(f"Jenjang      [{item['level']}]", lower=True),
        "cost": tanya(f"Skema biaya  [{item['cost']}]", lower=True),
        "deadline_year": tanya(f"Tahun batas  [{item['deadline_year']}]"),
        "url": tanya(f"URL          [{item['url'][:40]}]"),
        "description": tanya(f"Deskripsi    [{item.get('description', '')[:40]}]"),
    }
    ok, pesan = edit_program(db, pid, data)
    if ok:
        info(pesan)
    else:
        error(pesan)


def admin_hapus(db):
    """Sub-menu admin: Hapus program."""
    section("HAPUS PROGRAM")
    pid_str = tanya("ID program yang akan dihapus")
    if not pid_str.isdigit() or int(pid_str) <= 0:
        error("ID program harus berupa angka bulat positif.")
        return

    pid = int(pid_str)
    item = ambil_program_by_id(db, pid)
    if item is None:
        error(f"Program dengan ID #{pid} tidak ditemukan.")
        return

    print(f"\n  Akan dihapus: [{item['id']}] {item['title']}")
    konfirmasi = tanya("Ketik 'hapus' untuk konfirmasi", lower=True)
    if konfirmasi == "hapus":
        if hapus_program(db, pid):
            info("Program berhasil dihapus dan file data otomatis terupdate.")
        else:
            error("Gagal memperbarui file data setelah penghapusan.")
    else:
        error("Konfirmasi tidak sesuai. Ketik 'hapus' untuk menghapus program (penghapusan dibatalkan).")


def _lupa_pin(db):
    """Verifikasi data pengelola (huruf kapital harus persis) untuk mengganti PIN."""
    section("LUPA PIN - VERIFIKASI DATA")
    print("  Masukkan data berikut sesuai penulisan dan huruf kapital yang benar:\n")
    nama = tanya("Nama")
    nim = tanya("NIM")
    tanggal_lahir = tanya("Tanggal Lahir")

    if not cek_data_pemulihan(nama, nim, tanggal_lahir):
        error("Jawaban Anda salah.")
        return False

    info("Verifikasi data berhasil.")
    while True:
        pin_baru = tanya("Masukkan PIN baru (minimal 6 digit angka)")
        ok, pesan = ubah_pin_admin(db, pin_baru)
        if ok:
            info(pesan)
            return True
        error(pesan)


def admin_menu(db):
    """Menu Mode Pengelola dengan autentikasi PIN dan fitur Lupa PIN."""
    while True:
        section("MODE PENGELOLA - AUTENTIKASI")
        pin = tanya("PIN Pengelola")
        ok, pesan = cek_pin_admin(db, pin)
        if ok:
            info(pesan)
            break

        error(pesan)
        print("\n  [1] Coba masukkan PIN lagi")
        print("  [2] Lupa PIN")
        print("  [0] Kembali ke menu utama")
        opsi_pin = tanya("Pilih opsi", lower=True)

        if opsi_pin == "1":
            continue
        elif opsi_pin == "2":
            if _lupa_pin(db):
                break
            return
        elif opsi_pin == "0":
            return
        else:
            error(f"Pilihan opsi '{opsi_pin}' tidak valid. Kembali ke menu utama.")
            return

    while True:
        section("MENU PENGELOLA")
        print("  [1] Tambah program baru")
        print("  [2] Edit program")
        print("  [3] Hapus program")
        print("  [4] Lihat semua program (admin view)")
        print("  [5] Statistik database")
        print("  [6] Ganti PIN pengelola")
        print("  [0] Kembali ke menu utama")
        pilih = tanya("Pilih opsi", lower=True)

        if pilih == "0":
            return
        elif pilih == "1":
            admin_tambah(db)
        elif pilih == "2":
            admin_edit(db)
        elif pilih == "3":
            admin_hapus(db)
        elif pilih == "4":
            hasil = cari_program(db)
            cetak_program(hasil, ringkas=True)
        elif pilih == "5":
            cetak_statistik(ambil_statistik(db))
        elif pilih == "6":
            pin_baru = tanya("PIN baru (minimal 6 digit angka)")
            ok_pin, msg_pin = ubah_pin_admin(db, pin_baru)
            if ok_pin:
                info(msg_pin)
            else:
                error(msg_pin)
        else:
            error(f"Pilihan opsi '{pilih}' tidak valid. Masukkan angka 0-6 sesuai menu pengelola.")


def run_cli():
    """Perulangan utama aplikasi CLI."""
    db = buat_database()
    last_results = []

    cetak_header_utama()

    stat = ambil_statistik(db)
    print(f"\n  Database: {stat['total']} program "
          f"({stat['beasiswa']} beasiswa | {stat['pelatihan']} pelatihan)")

    opsi_utama = [
        ("1", "Lihat semua program"),
        ("2", "Cari & filter program"),
        ("3", "Lihat detail program (berdasarkan ID)"),
        ("4", "Ekspor hasil ke CSV"),
        ("5", "Mode Pengelola (tambah, edit, hapus, statistik)"),
    ]

    while True:
        print("\n" + garis("-", LEBAR))
        print("  MENU UTAMA")
        print(garis("-", LEBAR))
        for kode, label in opsi_utama:
            print(f"  [{kode}] {label}")
        print("  [0] Keluar")
        print(garis("-", LEBAR))

        menu = tanya("Pilih menu", lower=True)

        if menu == "0":
            print("\n  Terima kasih! Semoga informasi ini bermanfaat.")
            print("  #SDG4 #PendidikanBerkualitas\n")
            break
        elif menu == "1":
            berhasil, hasil = menu_lihat(db)
            if berhasil:
                last_results = hasil
        elif menu == "2":
            last_results = menu_cari(db)
        elif menu == "3":
            menu_detail(db)
        elif menu == "4":
            menu_ekspor(last_results)
        elif menu == "5":
            admin_menu(db)
        else:
            error(f"Pilihan menu '{menu}' tidak valid. Masukkan angka 0-5 sesuai daftar menu utama.")


if __name__ == "__main__":
    try:
        run_cli()
    except KeyboardInterrupt:
        print("\n\n  Program dihentikan oleh pengguna. Sampai jumpa!\n")
        sys.exit(0)
