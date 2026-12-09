"""
tampilan_terminal.py
--------------------
Bagian 4: Tampilan Terminal Sederhana.
Menggunakan fungsi, percabangan, dan perulangan dasar untuk menampilkan
menu, daftar program, detail program, statistik, dan pesan status.
"""

from Okta_data_dan_konfigurasi import LABEL_BIAYA, LABEL_KATEGORI, LEBAR


def garis(karakter="-", lebar=LEBAR):
    return karakter * lebar


def section(judul):
    print("\n" + garis("-"))
    print("  " + judul)
    print(garis("-"))


def info(pesan):
    print(f"  [✓] {pesan}")


def peringatan(pesan):
    print(f"  [!] {pesan}")


def error(pesan):
    print(f"  [✗] {pesan}")


def tanya(prompt, lower=False):
    nilai = input(f"  -> {prompt}: ").strip()
    if lower:
        return nilai.lower()
    return nilai


def label_kategori(kat):
    if kat in LABEL_KATEGORI:
        return LABEL_KATEGORI[kat]
    return kat.replace("_", " ").title()


def label_biaya(biaya):
    if biaya in LABEL_BIAYA:
        return LABEL_BIAYA[biaya]
    return biaya.replace("_", " ").title()


def cetak_header_utama():
    print("\nPENCARI PROGRAM BEASISWA & PELATIHAN GRATIS (SDG 4)")
    print("Pendidikan Berkualitas untuk Semua")
    print(garis("-"))


def cetak_program(items, ringkas=False):
    """Menampilkan daftar program ke terminal."""
    if not items:
        peringatan("Tidak ada program yang cocok dengan filter.")
        return

    print(f"\n  Ditemukan {len(items)} program:\n")
    nomor = 1
    for item in items:
        kat = label_kategori(item["category"])
        biaya = label_biaya(item["cost"])
        jenjang = item["level"].replace("_", " ").upper()

        print("  " + garis("-"))
        print(f"  {nomor:>2}. [ID #{item['id']}] {item['title']}")
        print(f"      Kategori     : {kat}")
        print(f"      Penyelenggara: {item['provider']}")
        print(f"      Target SDG 4 : {item['target_sdg4']}")
        print(f"      Jenjang      : {jenjang}")
        print(f"      Biaya        : {biaya}")
        print(f"      Tahun Batas  : {item['deadline_year']}")
        print(f"      URL          : {item['url']}")
        if not ringkas and item.get("description"):
            print(f"      Deskripsi    : {item['description']}")
        nomor += 1
    print("  " + garis("-"))


def cetak_statistik(stat):
    """Menampilkan ringkasan statistik program."""
    section("STATISTIK DATABASE")
    print(f"  Total program    : {stat['total']}")
    print(f"  Beasiswa         : {stat['beasiswa']}")
    print(f"  Pelatihan        : {stat['pelatihan']}")
    print(f"  Skema gratis     : {stat['gratis']}")
    print("\n  Program per Tahun:")
    for tahun in stat["per_tahun"]:
        jumlah = stat["per_tahun"][tahun]
        print(f"    {tahun}: {jumlah} program")


def cetak_detail(item):
    """Menampilkan detail lengkap satu program."""
    section(f"DETAIL PROGRAM - ID #{item['id']}")
    baris_detail = [
        ("Judul", item["title"]),
        ("Kategori", label_kategori(item["category"])),
        ("Penyelenggara", item["provider"]),
        ("Target SDG 4", item["target_sdg4"]),
        ("Jenjang", item["level"].replace("_", " ").upper()),
        ("Skema Biaya", label_biaya(item["cost"])),
        ("Tahun Batas", str(item["deadline_year"])),
        ("URL", item["url"]),
        ("Deskripsi", item.get("description", "")),
    ]
    for label, nilai in baris_detail:
        print(f"  {label:<15}: {nilai}")
