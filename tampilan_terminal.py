"""
tampilan_terminal.py
--------------------
Bagian 4: Antarmuka & Pemformatan Tampilan Terminal (CLI).
Berisi helper cetak pesan/garis/header, pembungkus teks, label kategori/biaya,
serta fungsi tampilan daftar program, detail program, statistik, dan banner utama.
"""

from __future__ import annotations

import textwrap
from datetime import datetime
from typing import Any

from data_dan_konfigurasi import LABEL_BIAYA, LABEL_KATEGORI, LEBAR


def garis(karakter: str = "─", lebar: int = LEBAR) -> str:
    return karakter * lebar


def header_box(judul: str, sub: str = "") -> None:
    print("\n" + garis("═"))
    print(f"  {judul}")
    if sub:
        print(f"  {sub}")
    print(garis("═"))


def section(judul: str) -> None:
    print("\n" + garis("─"))
    print(f"  ▸ {judul}")
    print(garis("─"))


def info(pesan: str) -> None:
    print(f"  [✓] {pesan}")


def peringatan(pesan: str) -> None:
    print(f"  [!] {pesan}")


def error(pesan: str) -> None:
    print(f"  [✗] {pesan}")


def tanya(prompt: str, lower: bool = False) -> str:
    nilai = input(f"  → {prompt}: ").strip()
    return nilai.lower() if lower else nilai


def wrap_teks(teks: str, lebar: int = 60, indent: int = 20) -> str:
    """Membungkus teks panjang agar rapi di terminal."""
    baris = textwrap.wrap(teks, width=lebar)
    if not baris:
        return ""
    spasi = " " * indent
    return ("\n" + spasi).join(baris)


def label_kategori(kat: str) -> str:
    return LABEL_KATEGORI.get(kat, kat.replace("_", " ").title())


def label_biaya(biaya: str) -> str:
    return LABEL_BIAYA.get(biaya, biaya.replace("_", " ").title())


def cetak_program(items: list[dict[str, Any]], ringkas: bool = False) -> None:
    """Cetak daftar program ke terminal dengan format yang rapi."""
    if not items:
        peringatan("Tidak ada program yang cocok dengan filter.")
        return

    print(f"\n  Ditemukan {len(items)} program:\n")
    for i, item in enumerate(items, 1):
        integ   = "✓" if item.get("integrity_ok", True) else "⚠"
        kat     = label_kategori(item["category"])
        biaya   = label_biaya(item["cost"])
        updated = f" (diperbarui {item['updated_at'][:10]})" if item.get("updated_at") else ""

        print(f"  {'─'*LEBAR}")
        print(f"  {i:>2}. [ID #{item['id']}] {integ}  {item['title']}")
        print(f"      Kategori     : {kat}")
        print(f"      Penyelenggara: {item['provider']}")
        print(f"      Target SDG 4 : {item['target_sdg4']}")
        print(f"      Jenjang      : {item['level'].replace('_',' ').upper()}")
        print(f"      Biaya        : {biaya}")
        print(f"      Tahun Batas  : {item['deadline_year']}{updated}")
        print(f"      URL          : {item['url']}")
        if not ringkas and item.get("description"):
            deskripsi = wrap_teks(item["description"], lebar=56, indent=22)
            print(f"      Deskripsi    : {deskripsi}")
    print(f"  {'─'*LEBAR}")


def cetak_statistik(stat: dict[str, Any]) -> None:
    """Tampilkan ringkasan statistik database."""
    section("STATISTIK DATABASE")
    print(f"  Total program    : {stat['total']}")
    print(f"  Beasiswa         : {stat['beasiswa']}")
    print(f"  Pelatihan        : {stat['pelatihan']}")
    print(f"  Skema gratis     : {stat['gratis']}")
    print()
    print("  Program per Tahun:")
    for tahun, jumlah in stat["per_tahun"].items():
        bar = "█" * jumlah
        print(f"    {tahun}: {bar} ({jumlah})")


def cetak_detail(item: dict[str, Any]) -> None:
    """Tampilkan detail lengkap satu program."""
    section(f"DETAIL PROGRAM — ID #{item['id']}")
    integ = "✓ VALID" if item.get("integrity_ok", True) else "⚠ PERINGATAN INTEGRITAS"
    rows = [
        ("Judul",          item["title"]),
        ("Kategori",       label_kategori(item["category"])),
        ("Penyelenggara",  item["provider"]),
        ("Target SDG 4",   item["target_sdg4"]),
        ("Jenjang",        item["level"].replace("_", " ").upper()),
        ("Skema Biaya",    label_biaya(item["cost"])),
        ("Tahun Batas",    str(item["deadline_year"])),
        ("URL",            item["url"]),
        ("Deskripsi",      wrap_teks(item.get("description", ""), lebar=52, indent=18)),
        ("Dibuat",         item.get("created_at", "")[:19].replace("T", " ")),
        ("Diperbarui",     (item.get("updated_at") or "-")[:19].replace("T", " ")),
        ("Integritas",     integ),
    ]
    for label, nilai in rows:
        print(f"  {label:<15}: {nilai}")


def cetak_header_utama() -> None:
    now = datetime.now().strftime("%d %B %Y, %H:%M")
    print("\n" + "═" * LEBAR)
    print("  ██████╗ ███████╗ ██████╗  ██╗  ██╗")
    print("  ██╔════╝██╔══███╗██╔════╝  ██║  ██║")
    print("  ╚█████╗ ██║  ██╔╝██║  ███╗ ███████║")
    print("   ╚═══██╗██║  ██║ ██║   ██║ ╚════██║")
    print("  ██████╔╝███████║ ╚██████╔╝       ██║")
    print("  ╚═════╝ ╚══════╝  ╚═════╝        ╚═╝")
    print()
    print("  PENCARI PROGRAM BEASISWA & PELATIHAN GRATIS")
    print("  Sustainable Development Goal 4 — Pendidikan Berkualitas")
    print(f"  {now}")
    print("═" * LEBAR)
