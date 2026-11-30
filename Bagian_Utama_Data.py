"""
╔══════════════════════════════════════════════════════════════════════════════╗
║        PENCARI PROGRAM BEASISWA & PELATIHAN GRATIS — SDG 4                 ║
║        Pendidikan Berkualitas untuk Semua (Sustainable Development Goal 4) ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Fitur Utama  : Pencarian, Filter, Tambah, Edit, Hapus, Ekspor Program     ║
║  Keamanan     : Parameterized SQL · PBKDF2-HMAC-SHA256 · HMAC Integrity   ║
║                 Input Sanitization · Path Traversal Guard · Rate Limiting  ║
║  Data Seed    : Diimpor dari Database.py                                   ║
║  Versi        : 2.0  |  Kelompok 3 Dasar Pemrograman                      ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from __future__ import annotations

import csv
import hashlib
import hmac
import json
import logging
import os
import re
import secrets
import sqlite3
import sys
import textwrap
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from Database import get_seed_programs

BASE_DIR   = Path(__file__).resolve().parent
DB_PATH    = BASE_DIR / "sdg4_programs.db"
EXPORT_DIR = BASE_DIR / "exports"
LOG_PATH   = BASE_DIR / "app_security.log"

INTEGRITY_KEY = os.environ.get(
    "SDG4_INTEGRITY_KEY",
    "sdg4-default-dev-key-change-in-production-2026",
).encode("utf-8")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler(LOG_PATH, encoding="utf-8")],
)
logger = logging.getLogger("sdg4_app")

# Lebar kolom tampilan terminal
LEBAR = 78

KATEGORI_INPUT = {
    "beasiswa",
    "pelatihan",
    "beasiswa_dan_pelatihan",
    "beasiswa_dan_pelatihan_teknologi",
}

JENJANG_INPUT = {
    "sma_smk", "d1", "d2", "d3", "d4", "s1", "s2_s3",
    "d3_d4_s1", "d1_d2_d3_d4_s1", "s1_d4", "umum_vokasi",
    "sma_smk_d1_d2_d3_d4_s1_umum", "sma_smk_ma_d3_d4_s1_s2",
}

BIAYA_INPUT = {
    "gratis_penuh",
    "gratis_bersyarat",
    "gratis_beasiswa_penuh",
    "uang_saku",
    "bantuan_pendidikan",
    "pelatihan_gratis",
}

LABEL_KATEGORI = {
    "beasiswa":                         "Beasiswa",
    "pelatihan":                        "Pelatihan",
    "beasiswa_dan_pelatihan":           "Beasiswa & Pelatihan",
    "beasiswa_dan_pelatihan_teknologi": "Beasiswa & Pelatihan Teknologi",
}

LABEL_BIAYA = {
    "gratis_penuh":          "Gratis Penuh",
    "gratis_bersyarat":      "Gratis Bersyarat",
    "gratis_beasiswa_penuh": "Gratis / Beasiswa Penuh",
    "uang_saku":             "Uang Saku",
    "bantuan_pendidikan":    "Bantuan Pendidikan",
    "pelatihan_gratis":      "Pelatihan 100% Gratis",
}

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

def info(pesan: str)    -> None: print(f"  [✓] {pesan}")
def peringatan(pesan: str) -> None: print(f"  [!] {pesan}")
def error(pesan: str)   -> None: print(f"  [✗] {pesan}")
def tanya(prompt: str)  -> str:  return input(f"  → {prompt}: ").strip()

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

class SecurityError(Exception):
    """Exception khusus untuk pelanggaran validasi atau keamanan."""

def sanitize_text(
    value: str,
    max_len: int = 150,
    allow_newline: bool = False,
    field: str = "Input",
) -> str:
    """Membersihkan teks: strip, hapus karakter kontrol, batasi panjang."""
    if not isinstance(value, str):
        raise SecurityError(f"{field} harus berupa teks.")
    cleaned = value.strip()
    if not allow_newline:
        cleaned = re.sub(r"[\r\n\t]+", " ", cleaned)
    cleaned = "".join(
        ch for ch in cleaned if ch.isprintable() or (allow_newline and ch == "\n")
    )
    if len(cleaned) > max_len:
        raise SecurityError(f"{field} terlalu panjang (maks {max_len} karakter).")
    return cleaned


def validate_choice(value: str, allowed: set[str], field: str) -> str:
    """Memvalidasi pilihan terhadap allowlist."""
    normalized = sanitize_text(value, max_len=80, field=field).lower()
    if normalized not in allowed:
        opsi = ", ".join(sorted(allowed))
        raise SecurityError(f"{field} '{normalized}' tidak valid.\n     Pilihan: {opsi}")
    return normalized


def validate_year(year_val: Any) -> int:
    """Validasi tahun antara 2024–2035."""
    try:
        year = int(year_val)
    except (TypeError, ValueError) as exc:
        raise SecurityError("Tahun harus berupa angka bulat.") from exc
    if not 2024 <= year <= 2035:
        raise SecurityError("Tahun harus antara 2024 dan 2035.")
    return year


def safe_export_path(filename: str) -> Path:
    """Mengamankan path ekspor dari serangan Path Traversal."""
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    clean_name = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(filename))
    if not clean_name or clean_name.startswith("."):
        clean_name = "hasil_sdg4.json"
    target = (EXPORT_DIR / clean_name).resolve()
    if EXPORT_DIR.resolve() not in target.parents:
        raise SecurityError("Path ekspor tidak diizinkan (Path Traversal terdeteksi).")
    return target

def hash_pin(pin: str) -> str:
    """Hash PIN dengan PBKDF2-HMAC-SHA256 + salt acak."""
    salt   = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", pin.encode(), salt.encode(), 120_000)
    return f"{salt}${digest.hex()}"

def verify_pin(pin: str, stored_hash: str) -> bool:
    """Verifikasi PIN dengan constant-time comparison (anti timing-attack)."""
    try:
        salt, hex_digest = stored_hash.split("$", 1)
        computed = hashlib.pbkdf2_hmac("sha256", pin.encode(), salt.encode(), 120_000)
        return hmac.compare_digest(computed.hex(), hex_digest)
    except Exception:
        return False

def compute_signature(row: dict[str, Any]) -> str:
    """Hitung HMAC-SHA256 untuk mendeteksi manipulasi data."""
    canonical = json.dumps(
        {k: row[k] for k in ("title", "provider", "category", "target_sdg4",
                              "level", "cost", "deadline_year", "url")},
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hmac.new(INTEGRITY_KEY, canonical, hashlib.sha256).hexdigest()

class SDG4Database:
    """
    Manajer basis data SQLite dengan fitur:
      • CRUD program beasiswa & pelatihan
      • Autentikasi PIN admin dengan rate-limiting
      • Verifikasi integritas data (HMAC)
      • Seed otomatis dari Database.py (INSERT OR IGNORE)
    """

    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA journal_mode = WAL;")
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            # Tabel programs
            conn.execute("""
                CREATE TABLE IF NOT EXISTS programs (
                    id            INTEGER PRIMARY KEY AUTOINCREMENT,
                    title         TEXT    NOT NULL UNIQUE,
                    provider      TEXT    NOT NULL,
                    category      TEXT    NOT NULL,
                    target_sdg4   TEXT    NOT NULL,
                    level         TEXT    NOT NULL,
                    cost          TEXT    NOT NULL,
                    deadline_year INTEGER NOT NULL,
                    url           TEXT    NOT NULL,
                    description   TEXT    NOT NULL DEFAULT '',
                    signature     TEXT    NOT NULL,
                    created_at    TEXT    NOT NULL,
                    updated_at    TEXT
                );
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS admin_auth (
                    id              INTEGER PRIMARY KEY CHECK (id = 1),
                    pin_hash        TEXT    NOT NULL,
                    failed_attempts INTEGER NOT NULL DEFAULT 0,
                    locked_until    TEXT
                );
            """)

            if conn.execute("SELECT COUNT(*) FROM admin_auth WHERE id=1;").fetchone()[0] == 0:
                conn.execute(
                    "INSERT INTO admin_auth (id,pin_hash,failed_attempts,locked_until)"
                    " VALUES (1,?,0,NULL);",
                    (hash_pin("123456"),),
                )

            now_iso    = datetime.now(timezone.utc).isoformat()
            seed_list  = get_seed_programs()
            inserted   = 0
            for item in seed_list:
                sig = compute_signature(item)
                cur = conn.execute("""
                    INSERT OR IGNORE INTO programs
                        (title,provider,category,target_sdg4,level,
                         cost,deadline_year,url,description,signature,created_at)
                    VALUES (?,?,?,?,?,?,?,?,?,?,?);
                """, (
                    item["title"], item["provider"], item["category"],
                    item["target_sdg4"], item["level"], item["cost"],
                    item["deadline_year"], item["url"],
                    item.get("description", ""), sig, now_iso,
                ))
                inserted += cur.rowcount
            if inserted:
                logger.info("Seed: %d/%d program baru ditambahkan.", inserted, len(seed_list))

    def statistik(self) -> dict[str, Any]:
        """Mengembalikan ringkasan statistik database."""
        with self._connect() as conn:
            total      = conn.execute("SELECT COUNT(*) FROM programs;").fetchone()[0]
            beasiswa   = conn.execute(
                "SELECT COUNT(*) FROM programs WHERE category LIKE ?;", ("%beasiswa%",)
            ).fetchone()[0]
            pelatihan  = conn.execute(
                "SELECT COUNT(*) FROM programs WHERE category LIKE ?;", ("%pelatihan%",)
            ).fetchone()[0]
            gratis     = conn.execute(
                "SELECT COUNT(*) FROM programs WHERE cost LIKE ?;", ("%gratis%",)
            ).fetchone()[0]
            th_rows    = conn.execute(
                "SELECT deadline_year, COUNT(*) AS n FROM programs "
                "GROUP BY deadline_year ORDER BY deadline_year;"
            ).fetchall()
        return {
            "total": total,
            "beasiswa": beasiswa,
            "pelatihan": pelatihan,
            "gratis": gratis,
            "per_tahun": {r["deadline_year"]: r["n"] for r in th_rows},
        }

    def verify_admin_pin(self, pin: str) -> tuple[bool, str]:
        now = datetime.now(timezone.utc)
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM admin_auth WHERE id=1;").fetchone()
            if row["locked_until"]:
                lock_dt = datetime.fromisoformat(row["locked_until"])
                if now < lock_dt:
                    sisa = int((lock_dt - now).total_seconds())
                    return False, f"Akun dikunci. Coba lagi dalam {sisa} detik."
            if verify_pin(pin, row["pin_hash"]):
                conn.execute(
                    "UPDATE admin_auth SET failed_attempts=0, locked_until=NULL WHERE id=1;"
                )
                logger.info("Login admin berhasil.")
                return True, "Autentikasi berhasil."
            attempts = int(row["failed_attempts"]) + 1
            if attempts >= 3:
                lock_until = datetime.fromtimestamp(
                    now.timestamp() + 60, tz=timezone.utc
                ).isoformat()
                conn.execute(
                    "UPDATE admin_auth SET failed_attempts=0, locked_until=? WHERE id=1;",
                    (lock_until,),
                )
                logger.warning("PIN gagal 3x — dikunci 60 detik.")
                return False, "PIN salah 3×. Akun dikunci 60 detik."
            conn.execute(
                "UPDATE admin_auth SET failed_attempts=? WHERE id=1;", (attempts,)
            )
            logger.warning("PIN gagal %d/3.", attempts)
            return False, f"PIN salah ({attempts}/3)."

    def update_admin_pin(self, new_pin: str) -> None:
        p = new_pin.strip()
        if len(p) < 6 or not p.isdigit():
            raise SecurityError("PIN harus angka minimal 6 digit.")
        with self._connect() as conn:
            conn.execute(
                "UPDATE admin_auth SET pin_hash=?, failed_attempts=0, locked_until=NULL WHERE id=1;",
                (hash_pin(p),),
            )
        logger.info("PIN admin diperbarui.")

    def add_program(self, data: dict[str, Any]) -> int:
        """Validasi & simpan program baru. Kembalikan ID baru."""
        title         = sanitize_text(data["title"],       150, field="Judul")
        provider      = sanitize_text(data["provider"],    120, field="Penyelenggara")
        category      = validate_choice(data["category"], KATEGORI_INPUT, "Kategori")
        target_sdg4   = sanitize_text(data["target_sdg4"], 150, field="Target SDG4")
        level         = validate_choice(data["level"],     JENJANG_INPUT, "Jenjang")
        cost          = validate_choice(data["cost"],      BIAYA_INPUT,   "Skema Biaya")
        deadline_year = validate_year(data["deadline_year"])
        url           = sanitize_text(data["url"],         300, field="URL")
        description   = sanitize_text(data["description"], 500, allow_newline=True, field="Deskripsi")

        if not title:
            raise SecurityError("Judul wajib diisi.")
        if not provider:
            raise SecurityError("Penyelenggara wajib diisi.")
        if not (url.startswith("https://") or url.startswith("http://")):
            raise SecurityError("URL harus diawali http:// atau https://.")

        sig     = compute_signature({**data, "title": title, "provider": provider,
                                     "category": category, "target_sdg4": target_sdg4,
                                     "level": level, "cost": cost,
                                     "deadline_year": deadline_year, "url": url})
        now_iso = datetime.now(timezone.utc).isoformat()

        with self._connect() as conn:
            cur = conn.execute("""
                INSERT INTO programs
                    (title,provider,category,target_sdg4,level,
                     cost,deadline_year,url,description,signature,created_at)
                VALUES (?,?,?,?,?,?,?,?,?,?,?);
            """, (title, provider, category, target_sdg4, level,
                  cost, deadline_year, url, description, sig, now_iso))
            new_id = int(cur.lastrowid)
        logger.info("Program ditambah ID=%d '%s'.", new_id, title)
        return new_id

    def update_program(self, program_id: int, data: dict[str, Any]) -> bool:
        """Edit program yang sudah ada berdasarkan ID."""
        pid = self._valid_id(program_id)
        # Ambil data lama dulu
        with self._connect() as conn:
            old = conn.execute("SELECT * FROM programs WHERE id=?;", (pid,)).fetchone()
        if old is None:
            return False
        old_dict = dict(old)

        def pick(key: str) -> str:
            return data.get(key, "").strip() or str(old_dict[key])

        title         = sanitize_text(pick("title"),       150, field="Judul")
        provider      = sanitize_text(pick("provider"),    120, field="Penyelenggara")
        category      = validate_choice(pick("category"), KATEGORI_INPUT, "Kategori")
        target_sdg4   = sanitize_text(pick("target_sdg4"), 150, field="Target SDG4")
        level         = validate_choice(pick("level"),     JENJANG_INPUT, "Jenjang")
        cost          = validate_choice(pick("cost"),      BIAYA_INPUT,   "Skema Biaya")
        deadline_year = validate_year(pick("deadline_year"))
        url           = sanitize_text(pick("url"),         300, field="URL")
        description   = sanitize_text(pick("description"), 500, allow_newline=True, field="Deskripsi")

        sig     = compute_signature({"title": title, "provider": provider,
                                     "category": category, "target_sdg4": target_sdg4,
                                     "level": level, "cost": cost,
                                     "deadline_year": deadline_year, "url": url})
        now_iso = datetime.now(timezone.utc).isoformat()

        with self._connect() as conn:
            cur = conn.execute("""
                UPDATE programs SET
                    title=?, provider=?, category=?, target_sdg4=?, level=?,
                    cost=?, deadline_year=?, url=?, description=?,
                    signature=?, updated_at=?
                WHERE id=?;
            """, (title, provider, category, target_sdg4, level,
                  cost, deadline_year, url, description, sig, now_iso, pid))
            updated = cur.rowcount > 0
        if updated:
            logger.info("Program diperbarui ID=%d.", pid)
        return updated

    def delete_program(self, program_id: int) -> bool:
        """Hapus program berdasarkan ID tervalidasi."""
        pid = self._valid_id(program_id)
        with self._connect() as conn:
            cur     = conn.execute("DELETE FROM programs WHERE id=?;", (pid,))
            deleted = cur.rowcount > 0
        if deleted:
            logger.info("Program dihapus ID=%d.", pid)
        return deleted

    def get_by_id(self, program_id: int) -> dict[str, Any] | None:
        """Ambil satu program berdasarkan ID."""
        pid = self._valid_id(program_id)
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM programs WHERE id=?;", (pid,)).fetchone()
        return dict(row) if row else None

    def search_programs(
        self,
        keyword:  str = "",
        category: str = "",
        level:    str = "",
        cost:     str = "",
        year:     int | None = None,
        sort_by:  str = "deadline_year",
    ) -> list[dict[str, Any]]:
        """Cari program dengan berbagai filter. Periksa integritas tiap baris."""
        clauses: list[str] = []
        params:  list[Any] = []

        kw = sanitize_text(keyword, 100, field="Kata kunci")
        if kw:
            clauses.append(
                "(title LIKE ? OR provider LIKE ? OR target_sdg4 LIKE ?"
                " OR description LIKE ? OR category LIKE ?)"
            )
            lk = f"%{kw}%"
            params.extend([lk, lk, lk, lk, lk])

        if category:
            cat = sanitize_text(category, 80).lower()
            clauses.append("category LIKE ?")
            params.append(f"%{cat}%")

        if level:
            lvl = sanitize_text(level, 80).lower()
            clauses.append("level LIKE ?")
            params.append(f"%{lvl}%")

        if cost:
            cst = sanitize_text(cost, 80).lower()
            clauses.append("cost LIKE ?")
            params.append(f"%{cst}%")

        if year is not None:
            clauses.append("deadline_year = ?")
            params.append(validate_year(year))

        valid_sorts = {"deadline_year", "title", "id", "provider"}
        order = sort_by if sort_by in valid_sorts else "deadline_year"

        sql = "SELECT * FROM programs"
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += f" ORDER BY {order} ASC, id ASC;"

        results: list[dict[str, Any]] = []
        with self._connect() as conn:
            for r in conn.execute(sql, params).fetchall():
                item = dict(r)
                expected = compute_signature(item)
                item["integrity_ok"] = hmac.compare_digest(expected, item.get("signature", ""))
                if not item["integrity_ok"]:
                    logger.warning("Integritas berubah! Program ID=%s.", item["id"])
                results.append(item)
        return results
    
    @staticmethod
    def _valid_id(program_id: Any) -> int:
        try:
            pid = int(program_id)
        except (TypeError, ValueError) as exc:
            raise SecurityError("ID program harus berupa angka.") from exc
        if pid <= 0:
            raise SecurityError("ID program harus > 0.")
        return pid

def export_results(items: list[dict[str, Any]], fmt: str, filename: str) -> Path:
    """Ekspor daftar program ke JSON atau CSV secara aman."""
    fmt_clean = validate_choice(fmt, {"json", "csv"}, "Format ekspor")
    target    = safe_export_path(filename)
    if fmt_clean == "json" and target.suffix.lower() != ".json":
        target = target.with_suffix(".json")
    elif fmt_clean == "csv" and target.suffix.lower() != ".csv":
        target = target.with_suffix(".csv")

    rows = [{k: v for k, v in row.items() if k != "signature"} for row in items]

    if fmt_clean == "json":
        with open(target, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=2, ensure_ascii=False)
    else:
        fields = ["id","title","provider","category","target_sdg4","level",
                  "cost","deadline_year","url","description","integrity_ok","created_at","updated_at"]
        with open(target, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            for row in rows:
                w.writerow({k: row.get(k, "") for k in fields})

    logger.info("Ekspor %s — %d item → %s", fmt_clean.upper(), len(rows), target.name)
    return target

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
        ("Deskripsi",      wrap_teks(item.get("description",""), lebar=52, indent=18)),
        ("Dibuat",         item.get("created_at","")[:19].replace("T"," ")),
        ("Diperbarui",     (item.get("updated_at") or "-")[:19].replace("T"," ")),
        ("Integritas",     integ),
    ]
    for label, nilai in rows:
        print(f"  {label:<15}: {nilai}")

def menu_lihat(db: SDG4Database) -> list[dict[str, Any]]:
    """Menu 1: Lihat semua program dengan opsi urutan."""
    section("LIHAT SEMUA PROGRAM")
    print("  Urutkan berdasarkan:")
    print("  [1] Tahun Batas  [2] Judul A-Z  [3] Penyelenggara  [4] ID")
    pilih = tanya("Urutan (Enter = tahun batas)")
    sort_map = {"1": "deadline_year", "2": "title", "3": "provider", "4": "id"}
    sort_by  = sort_map.get(pilih, "deadline_year")

    hasil = db.search_programs(sort_by=sort_by)
    cetak_program(hasil)
    return hasil


def menu_cari(db: SDG4Database) -> list[dict[str, Any]]:
    """Menu 2: Pencarian & filter multikriteria."""
    section("CARI & FILTER PROGRAM")
    print("  (Kosongkan field untuk melewati filter tersebut)\n")
    keyword  = tanya("Kata kunci (judul/penyedia/deskripsi)")
    category = tanya("Kategori  (beasiswa / pelatihan / beasiswa_dan_pelatihan)")
    level    = tanya("Jenjang   (sma_smk / s1 / s2_s3 / d3_d4_s1 / umum_vokasi)")
    cost     = tanya("Biaya     (gratis / bersyarat / uang_saku)")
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


def menu_detail(db: SDG4Database) -> None:
    """Menu 3: Lihat detail satu program berdasarkan ID."""
    section("LIHAT DETAIL PROGRAM")
    pid_str = tanya("Masukkan ID program")
    try:
        item = db.get_by_id(int(pid_str))
        if item:
            expected = compute_signature(item)
            item["integrity_ok"] = hmac.compare_digest(expected, item.get("signature", ""))
            cetak_detail(item)
        else:
            peringatan(f"Program dengan ID #{pid_str} tidak ditemukan.")
    except (ValueError, SecurityError) as e:
        error(str(e))


def menu_ekspor(db: SDG4Database, last_results: list[dict[str, Any]]) -> None:
    """Menu 4: Ekspor hasil ke JSON / CSV."""
    section("EKSPOR DATA")
    if not last_results:
        peringatan("Belum ada hasil pencarian. Gunakan menu Lihat/Cari terlebih dahulu.")
        return
    print(f"  Data yang akan diekspor: {len(last_results)} program\n")
    fmt   = tanya("Format (json / csv)")
    fname = tanya("Nama file (contoh: program_sdg4.json)")
    path  = export_results(last_results, fmt, fname)
    info(f"Berhasil disimpan di: {path}")

def admin_tambah(db: SDG4Database) -> None:
    """Sub-menu: Tambah program baru."""
    section("TAMBAH PROGRAM BARU")
    print(f"  Kategori  : {', '.join(sorted(KATEGORI_INPUT))}")
    print(f"  Jenjang   : {', '.join(sorted(JENJANG_INPUT))}")
    print(f"  Skema Biaya: {', '.join(sorted(BIAYA_INPUT))}\n")
    data = {
        "title":        tanya("Judul program"),
        "provider":     tanya("Penyelenggara"),
        "category":     tanya("Kategori"),
        "target_sdg4":  tanya("Target SDG 4 (cth: Target 4.4 Keterampilan Teknis)"),
        "level":        tanya("Jenjang/Sasaran"),
        "cost":         tanya("Skema biaya"),
        "deadline_year": tanya("Tahun batas (2024-2035)"),
        "url":          tanya("URL resmi (https://...)"),
        "description":  tanya("Deskripsi singkat"),
    }
    new_id = db.add_program(data)
    info(f"Program berhasil ditambahkan! ID baru: #{new_id}")


def admin_edit(db: SDG4Database) -> None:
    """Sub-menu: Edit program yang sudah ada."""
    section("EDIT PROGRAM")
    pid_str = tanya("ID program yang ingin diedit")
    try:
        pid  = int(pid_str)
        item = db.get_by_id(pid)
    except ValueError:
        error("ID harus berupa angka.")
        return
    if not item:
        peringatan(f"Program ID #{pid_str} tidak ditemukan.")
        return

    cetak_detail({**item, "integrity_ok": True})
    print(f"\n  {'─'*LEBAR}")
    print("  Tekan Enter pada field yang TIDAK ingin diubah.\n")
    data = {
        "title":        tanya(f"Judul        [{item['title'][:40]}]"),
        "provider":     tanya(f"Penyedia     [{item['provider'][:40]}]"),
        "category":     tanya(f"Kategori     [{item['category']}]"),
        "target_sdg4":  tanya(f"Target SDG4  [{item['target_sdg4'][:40]}]"),
        "level":        tanya(f"Jenjang      [{item['level']}]"),
        "cost":         tanya(f"Skema biaya  [{item['cost']}]"),
        "deadline_year": tanya(f"Tahun batas  [{item['deadline_year']}]"),
        "url":          tanya(f"URL          [{item['url'][:40]}]"),
        "description":  tanya(f"Deskripsi    [{item.get('description','')[:40]}]"),
    }
    if db.update_program(pid, data):
        info("Program berhasil diperbarui.")
    else:
        peringatan("Tidak ada perubahan yang disimpan.")


def admin_hapus(db: SDG4Database) -> None:
    """Sub-menu: Hapus program."""
    section("HAPUS PROGRAM")
    pid_str = tanya("ID program yang akan dihapus")
    try:
        pid  = int(pid_str)
        item = db.get_by_id(pid)
    except ValueError:
        error("ID harus berupa angka.")
        return
    if not item:
        peringatan(f"Program ID #{pid_str} tidak ditemukan.")
        return

    print(f"\n  Akan dihapus: [{item['id']}] {item['title']}")
    konfirmasi = tanya("Ketik 'hapus' untuk konfirmasi")
    if konfirmasi.lower() == "hapus":
        db.delete_program(pid)
        info("Program berhasil dihapus.")
    else:
        peringatan("Penghapusan dibatalkan.")


def admin_menu(db: SDG4Database) -> None:
    """Menu Mode Pengelola — dilindungi PIN."""
    section("MODE PENGELOLA — AUTENTIKASI")
    pin = tanya("PIN Pengelola (default: 123456)")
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
        pilih = tanya("Pilih opsi")

        try:
            if   pilih == "0": break
            elif pilih == "1": admin_tambah(db)
            elif pilih == "2": admin_edit(db)
            elif pilih == "3": admin_hapus(db)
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
                peringatan("Pilihan tidak dikenali.")
        except SecurityError as e:
            error(str(e))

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


def run_cli() -> None:
    """Loop utama aplikasi CLI."""
    db           = SDG4Database(DB_PATH)
    last_results : list[dict[str, Any]] = []

    cetak_header_utama()

    # Tampilkan statistik singkat saat startup
    stat = db.statistik()
    print(f"\n  Database: {stat['total']} program "
          f"({stat['beasiswa']} beasiswa · {stat['pelatihan']} pelatihan)\n")

    while True:
        print("\n" + "─" * LEBAR)
        print("  MENU UTAMA")
        print("─" * LEBAR)
        print("  [1] Lihat semua program")
        print("  [2] Cari & filter program")
        print("  [3] Lihat detail program (berdasarkan ID)")
        print("  [4] Ekspor hasil ke JSON / CSV")
        print("  [5] Mode Pengelola (tambah · edit · hapus · statistik)")
        print("  [0] Keluar")
        print("─" * LEBAR)

        menu = tanya("Pilih menu")
        try:
            if menu == "0":
                print("\n  Terima kasih! Semoga informasi ini bermanfaat.")
                print("  #SDG4 #PendidikanBerkualitas\n")
                break
            elif menu == "1":
                last_results = menu_lihat(db)
            elif menu == "2":
                last_results = menu_cari(db)
            elif menu == "3":
                menu_detail(db)
            elif menu == "4":
                menu_ekspor(db, last_results)
            elif menu == "5":
                admin_menu(db)
            else:
                peringatan("Pilihan tidak valid. Ketik 0–5.")
        except SecurityError as sec_err:
            logger.warning("SecurityError: %s", sec_err)
            error(str(sec_err))
        except ValueError as val_err:
            error(f"Input tidak valid: {val_err}")
        except Exception as exc:
            logger.error("Kesalahan tak terduga: %s", exc, exc_info=True)
            error("Terjadi kesalahan sistem. Periksa app_security.log untuk detail.")


if __name__ == "__main__":
    try:
        run_cli()
    except KeyboardInterrupt:
        print("\n\n  Program dihentikan oleh pengguna. Sampai jumpa!\n")
        sys.exit(0)
