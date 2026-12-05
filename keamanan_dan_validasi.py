"""
keamanan_dan_validasi.py
------------------------
Bagian 2: Keamanan, Validasi Input, dan Kriptografi.
Berisi sanitasi input, validasi pilihan & tahun, proteksi Path Traversal,
hashing PIN (PBKDF2-HMAC-SHA256), serta verifikasi integritas data (HMAC-SHA256).
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
from pathlib import Path
from typing import Any

from data_dan_konfigurasi import EXPORT_DIR, INTEGRITY_KEY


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
    """Memvalidasi pilihan terhadap allowlist dengan normalisasi huruf kecil & spasi."""
    cleaned = sanitize_text(value, max_len=80, field=field).lower()
    normalized = re.sub(r"[\s-]+", "_", cleaned)
    if normalized in allowed:
        return normalized
    if cleaned in allowed:
        return cleaned
    opsi = ", ".join(sorted(allowed))
    raise SecurityError(f"{field} '{cleaned}' tidak valid.\n     Pilihan: {opsi}")


def normalize_url(value: str) -> str:
    """Normalisasi skema dan domain URL menjadi huruf kecil sesuai syarat sistem."""
    url = sanitize_text(value, 300, field="URL")
    match = re.match(r"^(https?://)([^/]+)(.*)$", url, flags=re.IGNORECASE)
    if not match:
        raise SecurityError("URL harus diawali http:// atau https://.")
    scheme, host, rest = match.groups()
    return f"{scheme.lower()}{host.lower()}{rest}"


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
    clean_name = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(filename)).lower()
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
