"""
╔══════════════════════════════════════════════════════════════════════════════╗
║        PENCARI PROGRAM BEASISWA & PELATIHAN GRATIS — SDG 4                   ║
║        Pendidikan Berkualitas untuk Semua (Sustainable Development Goal 4)   ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Bagian 5     : Menu Interaktif Pengguna, Mode Pengelola, & Titik Masuk      ║
║  Fitur Utama  : Pencarian, Filter, Tambah, Edit, Hapus, Ekspor Program       ║
║  Keamanan     : Parameterized SQL · PBKDF2-HMAC-SHA256 · HMAC Integrity      ║
║                 Input Sanitization · Path Traversal Guard · Rate Limiting    ║
║  Versi        : 2.0  |  Kelompok 3 Dasar Pemrograman                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import hmac
import re
from typing import Any

from basis_data_dan_ekspor import SDG4Database, export_results
from data_dan_konfigurasi import (
    BIAYA_INPUT,
    DB_PATH,
    JENJANG_INPUT,
    KATEGORI_INPUT,
    LEBAR,
    logger,
)
from keamanan_dan_validasi import SecurityError, compute_signature, validate_year
from tampilan_terminal import (
    cetak_detail,
    cetak_header_utama,
    cetak_program,
    cetak_statistik,
    error,
    header_box,
    info,
    peringatan,
    section,
    tanya,
)


def menu_lihat(db: SDG4Database) -> list[dict[str, Any]]:
    """Menu 1: Lihat semua program dengan opsi urutan."""
    section("LIHAT SEMUA PROGRAM")
    print("  Urutkan berdasarkan:")
    print("  [1] Tahun Batas  [2] Judul A-Z  [3] Penyelenggara  [4] ID")
    pilih = tanya("Urutan (Enter = tahun batas)", lower=True)
    sort_map = {"": "deadline_year", "1": "deadline_year", "2": "title", "3": "provider", "4": "id"}
    if pilih not in sort_map:
        raise SecurityError(
            f"Pilihan urutan '{pilih}' tidak valid. Masukkan angka 1–4 atau tekan Enter."
        )
    sort_by = sort_map[pilih]

    hasil = db.search_programs(sort_by=sort_by)
    cetak_program(hasil)
    return hasil


def _validasi_filter_parsial(nilai: str, allowlist: set[str], nama_field: str) -> str:
    """Validasi filter parsial agar cocok dengan setidaknya satu nilai di allowlist."""
    bersih = nilai.strip().lower()
    if not bersih:
        return ""
    normal = re.sub(r"[\s-]+", "_", bersih)
    if any(normal in item for item in allowlist):
        return normal
    if any(bersih in item for item in allowlist):
        return bersih
    opsi = ", ".join(sorted(allowlist))
    raise SecurityError(
        f"{nama_field} '{bersih}' tidak dikenali.\n     Contoh/pilihan valid: {opsi}"
    )


def menu_cari(db: SDG4Database) -> list[dict[str, Any]]:
    """Menu 2: Pencarian & filter multikriteria."""
    section("CARI & FILTER PROGRAM")
    print("  (Kosongkan field untuk melewati filter tersebut)\n")
    keyword  = tanya("Kata kunci (judul/penyedia/deskripsi)", lower=True)
    category = _validasi_filter_parsial(
        tanya("Kategori  (beasiswa / pelatihan / beasiswa_dan_pelatihan)", lower=True),
        KATEGORI_INPUT,
        "Kategori",
    )
    level    = _validasi_filter_parsial(
        tanya("Jenjang   (sma_smk / s1 / s2_s3 / d3_d4_s1 / umum_vokasi)", lower=True),
        JENJANG_INPUT,
        "Jenjang",
    )
    cost     = _validasi_filter_parsial(
        tanya("Biaya     (gratis / bersyarat / uang_saku)", lower=True),
        BIAYA_INPUT,
        "Skema biaya",
    )
    year_str = tanya("Tahun batas (misal 2026, kosongkan=semua)")

    year_val: int | None = None
    if year_str:
        year_val = validate_year(year_str)

    hasil = db.search_programs(
        keyword=keyword, category=category, level=level,
        cost=cost, year=year_val,
    )
    cetak_program(hasil)
    return hasil


def menu_detail(db: SDG4Database) -> bool:
    """Menu 3: Lihat detail satu program berdasarkan ID."""
    section("LIHAT DETAIL PROGRAM")
    pid_str = tanya("Masukkan ID program")
    try:
        pid  = int(pid_str)
        item = db.get_by_id(pid)
    except ValueError:
        error("ID program harus berupa angka bulat positif (contoh: 1).")
        return False
    except SecurityError as e:
        error(str(e))
        return False

    if not item:
        error(f"Program dengan ID #{pid_str} tidak ditemukan. Periksa daftar ID pada menu [1] atau [2].")
        return False

    expected = compute_signature(item)
    item["integrity_ok"] = hmac.compare_digest(expected, item.get("signature", ""))
    cetak_detail(item)
    return True


def menu_ekspor(db: SDG4Database, last_results: list[dict[str, Any]]) -> bool:
    """Menu 4: Ekspor hasil ke JSON / CSV."""
    section("EKSPOR DATA")
    if not last_results:
        error("Belum ada hasil pencarian untuk diekspor. Jalankan menu [1] atau [2] terlebih dahulu.")
        return False
    print(f"  Data yang akan diekspor: {len(last_results)} program\n")
    fmt   = tanya("Format (json / csv)", lower=True)
    fname = tanya("Nama file (contoh: program_sdg4.json)", lower=True)
    if not fname:
        raise SecurityError("Nama file ekspor wajib diisi (contoh: program_sdg4.json).")
    path  = export_results(last_results, fmt, fname)
    info(f"Berhasil disimpan di: {path}")
    return True


def admin_tambah(db: SDG4Database) -> None:
    """Sub-menu: Tambah program baru."""
    section("TAMBAH PROGRAM BARU")
    print(f"  Kategori  : {', '.join(sorted(KATEGORI_INPUT))}")
    print(f"  Jenjang   : {', '.join(sorted(JENJANG_INPUT))}")
    print(f"  Skema Biaya: {', '.join(sorted(BIAYA_INPUT))}\n")
    data = {
        "title":         tanya("Judul program"),
        "provider":      tanya("Penyelenggara"),
        "category":      tanya("Kategori", lower=True),
        "target_sdg4":   tanya("Target SDG 4 (cth: Target 4.4 Keterampilan Teknis)"),
        "level":         tanya("Jenjang/Sasaran", lower=True),
        "cost":          tanya("Skema biaya", lower=True),
        "deadline_year": tanya("Tahun batas (2024-2035)"),
        "url":           tanya("URL resmi (https://...)"),
        "description":   tanya("Deskripsi singkat"),
    }
    new_id = db.add_program(data)
    info(f"Program berhasil ditambahkan! ID baru: #{new_id}")


def _label_menu(kode: str, teks: str, terpilih: set[str]) -> str:
    """Format label menu dengan penanda jika sudah pernah dipilih."""
    tanda = " [sudah dipilih]" if kode in terpilih else ""
    return f"  [{kode}] {teks}{tanda}"


def admin_edit(db: SDG4Database) -> bool:
    """Sub-menu: Edit program yang sudah ada."""
    section("EDIT PROGRAM")
    pid_str = tanya("ID program yang ingin diedit")
    try:
        pid  = int(pid_str)
        item = db.get_by_id(pid)
    except ValueError:
        error("ID program harus berupa angka bulat positif.")
        return False
    if not item:
        error(f"Program dengan ID #{pid_str} tidak ditemukan.")
        return False

    cetak_detail({**item, "integrity_ok": True})
    print(f"\n  {'─'*LEBAR}")
    print("  Tekan Enter pada field yang TIDAK ingin diubah.\n")
    data = {
        "title":         tanya(f"Judul        [{item['title'][:40]}]"),
        "provider":      tanya(f"Penyedia     [{item['provider'][:40]}]"),
        "category":      tanya(f"Kategori     [{item['category']}]", lower=True),
        "target_sdg4":   tanya(f"Target SDG4  [{item['target_sdg4'][:40]}]"),
        "level":         tanya(f"Jenjang      [{item['level']}]", lower=True),
        "cost":          tanya(f"Skema biaya  [{item['cost']}]", lower=True),
        "deadline_year": tanya(f"Tahun batas  [{item['deadline_year']}]"),
        "url":           tanya(f"URL          [{item['url'][:40]}]"),
        "description":   tanya(f"Deskripsi    [{item.get('description','')[:40]}]"),
    }
    if db.update_program(pid, data):
        info("Program berhasil diperbarui.")
    else:
        peringatan("Tidak ada perubahan yang disimpan.")
    return True


def admin_hapus(db: SDG4Database) -> bool:
    """Sub-menu: Hapus program."""
    section("HAPUS PROGRAM")
    pid_str = tanya("ID program yang akan dihapus")
    try:
        pid  = int(pid_str)
        item = db.get_by_id(pid)
    except ValueError:
        error("ID program harus berupa angka bulat positif.")
        return False
    if not item:
        error(f"Program dengan ID #{pid_str} tidak ditemukan.")
        return False

    print(f"\n  Akan dihapus: [{item['id']}] {item['title']}")
    konfirmasi = tanya("Ketik 'hapus' untuk konfirmasi", lower=True)
    if konfirmasi.lower() == "hapus":
        db.delete_program(pid)
        info("Program berhasil dihapus.")
    else:
        error("Konfirmasi tidak sesuai. Ketik 'hapus' untuk menghapus program (penghapusan dibatalkan).")
    return True


def admin_menu(db: SDG4Database) -> None:
    """Menu Mode Pengelola — dilindungi PIN."""
    section("MODE PENGELOLA — AUTENTIKASI")
    pin = tanya("PIN Pengelola")
    ok, msg = db.verify_admin_pin(pin)
    if ok:
        info(msg)
    else:
        error(msg)
        return

    while True:
        header_box("MENU PENGELOLA", "Kelola database program beasiswa & pelatihan")
        print("  [1] Tambah program baru")
        print("  [2] Edit program")
        print("  [3] Hapus program")
        print("  [4] Lihat semua program (admin view)")
        print("  [5] Statistik database")
        print("  [6] Ganti PIN pengelola")
        print("  [0] Kembali ke menu utama")
        pilih = tanya("Pilih opsi", lower=True)

        try:
            if pilih == "0":
                return
            elif pilih == "1":
                admin_tambah(db)
            elif pilih == "2":
                admin_edit(db)
            elif pilih == "3":
                admin_hapus(db)
            elif pilih == "4":
                hasil = db.search_programs()
                cetak_program(hasil, ringkas=True)
            elif pilih == "5":
                cetak_statistik(db.statistik())
            elif pilih == "6":
                new_pin = tanya("PIN baru (minimal 6 digit angka)")
                db.update_admin_pin(new_pin)
                info("PIN pengelola berhasil diperbarui.")
            else:
                error(
                    f"Pilihan opsi '{pilih}' tidak valid. "
                    "Masukkan angka 0–6 sesuai menu pengelola."
                )
        except (SecurityError, ValueError) as e:
            error(str(e))


def run_cli() -> None:
    """Loop utama aplikasi CLI."""
    db            = SDG4Database(DB_PATH)
    last_results  : list[dict[str, Any]] = []
    menu_terpilih : set[str] = set()

    cetak_header_utama()

    stat = db.statistik()
    print(f"\n  Database: {stat['total']} program "
          f"({stat['beasiswa']} beasiswa · {stat['pelatihan']} pelatihan)\n")

    opsi_utama = [
        ("1", "Lihat semua program"),
        ("2", "Cari & filter program"),
        ("3", "Lihat detail program (berdasarkan ID)"),
        ("4", "Ekspor hasil ke JSON / CSV"),
        ("5", "Mode Pengelola (tambah · edit · hapus · statistik)"),
    ]

    while True:
        print("\n" + "─" * LEBAR)
        print("  MENU UTAMA")
        print("─" * LEBAR)
        for kode, label in opsi_utama:
            print(_label_menu(kode, label, menu_terpilih))
        print("  [0] Keluar")
        print("─" * LEBAR)

        menu = tanya("Pilih menu", lower=True)
        if menu == "1" and "1" in menu_terpilih:
            error(
                "Menu [1] sudah dipilih sebelumnya dan tidak boleh dipilih lagi. "
                "Silakan pilih menu 2–5 atau [0] untuk keluar."
            )
            continue

        try:
            if menu == "0":
                print("\n  Terima kasih! Semoga informasi ini bermanfaat.")
                print("  #SDG4 #PendidikanBerkualitas\n")
                break
            elif menu == "1":
                last_results = menu_lihat(db)
                menu_terpilih.add("1")
            elif menu == "2":
                last_results = menu_cari(db)
            elif menu == "3":
                menu_detail(db)
            elif menu == "4":
                menu_ekspor(db, last_results)
            elif menu == "5":
                admin_menu(db)
            else:
                error(
                    f"Pilihan menu '{menu}' tidak valid. "
                    "Masukkan angka 0–5 sesuai daftar menu utama."
                )
        except SecurityError as sec_err:
            logger.warning("SecurityError: %s", sec_err)
            error(str(sec_err))
        except ValueError as val_err:
            error(f"Input tidak valid: {val_err}")
        except Exception as exc:
            logger.error("Kesalahan tak terduga: %s", exc, exc_info=True)
            error("Terjadi kesalahan sistem. Silakan coba lagi.")


if __name__ == "__main__":
    try:
        run_cli()
    except KeyboardInterrupt:
        print("\n\n  Program dihentikan oleh pengguna. Sampai jumpa!\n")
        sys.exit(0)
