"""
basis_data_dan_ekspor.py
------------------------
Bagian 3: Manajer Basis Data SQLite & Ekspor Data.
Berisi kelas SDG4Database (inisialisasi tabel, seed otomatis, CRUD program,
pencarian/filter, autentikasi PIN dengan rate-limiting, dan statistik)
serta fungsi export_results untuk ekspor ke JSON dan CSV.
"""

from __future__ import annotations

import csv
import hmac
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from data_dan_konfigurasi import (
    BIAYA_INPUT,
    DB_PATH,
    JENJANG_INPUT,
    KATEGORI_INPUT,
    get_seed_programs,
    logger,
)
from keamanan_dan_validasi import (
    SecurityError,
    compute_signature,
    hash_pin,
    normalize_url,
    safe_export_path,
    sanitize_text,
    validate_choice,
    validate_year,
    verify_pin,
)


class SDG4Database:
    """
    Manajer basis data SQLite dengan fitur:
      • CRUD program beasiswa & pelatihan
      • Autentikasi PIN admin dengan rate-limiting
      • Verifikasi integritas data (HMAC)
      • Seed otomatis dari data_dan_konfigurasi.py (INSERT OR IGNORE)
    """

    def __init__(self, db_path: Path | str = DB_PATH) -> None:
        self.db_path = db_path
        self._is_memory = str(db_path) == ":memory:"
        self._mem_conn: sqlite3.Connection | None = None
        if self._is_memory:
            self._mem_conn = sqlite3.connect(":memory:", timeout=10.0)
            self._mem_conn.row_factory = sqlite3.Row
            self._mem_conn.execute("PRAGMA foreign_keys = ON;")
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        if self._is_memory and self._mem_conn is not None:
            return self._mem_conn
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
                    (hash_pin("190109"),),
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
        url           = normalize_url(data["url"])
        description   = sanitize_text(data["description"], 500, allow_newline=True, field="Deskripsi")

        if not title:
            raise SecurityError("Judul wajib diisi.")
        if not provider:
            raise SecurityError("Penyelenggara wajib diisi.")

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
        url           = normalize_url(pick("url"))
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
        fields = ["id", "title", "provider", "category", "target_sdg4", "level",
                  "cost", "deadline_year", "url", "description", "integrity_ok", "created_at", "updated_at"]
        with open(target, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            for row in rows:
                w.writerow({k: row.get(k, "") for k in fields})

    logger.info("Ekspor %s — %d item → %s", fmt_clean.upper(), len(rows), target.name)
    return target
