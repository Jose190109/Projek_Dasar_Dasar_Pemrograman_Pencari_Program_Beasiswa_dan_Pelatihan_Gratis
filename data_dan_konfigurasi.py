"""
data_dan_konfigurasi.py
-----------------------
Bagian 1: Konfigurasi Aplikasi, Konstanta Validasi, Logging, dan Data Seed.
Berisi pengaturan path database/ekspor/log, kunci integritas HMAC,
daftar allowlist & label tampilan, serta data awal program SDG 4.
"""

from __future__ import annotations

import logging
import os
from pathlib import Path

BASE_DIR   = Path(__file__).resolve().parent
DB_PATH    = ":memory:"
EXPORT_DIR = BASE_DIR / "exports"

INTEGRITY_KEY = os.environ.get(
    "SDG4_INTEGRITY_KEY",
    "sdg4-default-dev-key-change-in-production-2026",
).encode("utf-8")

logger = logging.getLogger("sdg4_app")
logger.setLevel(logging.INFO)
if not logger.handlers:
    logger.addHandler(logging.NullHandler())

LEBAR = 78

KATEGORI_INPUT = {
    "beasiswa",
    "pelatihan",
    "beasiswa_dan_pelatihan",
    "beasiswa_dan_pelatihan_teknologi",
}

JENJANG_INPUT = {
    "sma_smk", "d1", "d2", "d3", "d4", "s1", "s2_s3",
    "d3_d4_s1", "d1_d2_d3_d4_s1", "s1_d4", "s1_s2_s3",
    "d3_d4_s1_s2", "d2_d3_s1_s2_s3", "sma_smk_umum", "umum_vokasi",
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

KOLOM = [
    "title", "provider", "category", "target_sdg4",
    "level", "cost", "deadline_year", "url", "description",
]

SEED_PROGRAMS = [
    {
        "title": "Beasiswa Pendidikan Vokasi & Literasi Digital SDG 4",
        "provider": "Konsorsium Pendidikan Terbuka Nusantara",
        "category": "beasiswa",
        "target_sdg4": "Target 4.4 (Keterampilan Teknis & Kejuruan)",
        "level": "sma_smk",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://example.org/sdg4-vokasi-digital",
        "description": (
            "Bantuan biaya pendidikan dan sertifikasi keterampilan digital dasar "
            "bagi lulusan SMA/SMK."
        ),
    },
    {
        "title": "Pelatihan Gratis Pengajar Inklusif & Literasi Numerasi",
        "provider": "Akademi Guru Berkualitas",
        "category": "pelatihan",
        "target_sdg4": "Target 4.c (Kualifikasi & Pelatihan Guru)",
        "level": "umum_vokasi",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://example.org/sdg4-guru-inklusif",
        "description": (
            "Pelatihan daring gratis untuk pendidik mengenai metode belajar "
            "inklusif dan numerasi."
        ),
    },
    {
        "title": "Beasiswa Riset & Studi Sarjana STEM Berkelanjutan",
        "provider": "Yayasan Sains & Masa Depan",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Setara)",
        "level": "s1",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://example.org/sdg4-stem-s1",
        "description": (
            "Dukungan UKT penuh dan tunjangan buku untuk mahasiswa S1 "
            "bidang sains dan teknologi."
        ),
    },
    {
        "title": "Bootcamp Gratis Analisis Data & Keamanan Siber Pemula",
        "provider": "Pusat Talenta Digital Publik",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Kerja & Kewirausahaan)",
        "level": "umum_vokasi",
        "cost": "gratis_bersyarat",
        "deadline_year": 2026,
        "url": "https://example.org/sdg4-data-keamanan",
        "description": (
            "Pelatihan intensif gratis dengan syarat menyelesaikan proyek akhir "
            "dan kehadiran minimal 85%."
        ),
    },
    {
        "title": "Beasiswa Pascasarjana Kebijakan Pendidikan & Kesetaraan",
        "provider": "Inisiatif Global SDG 4",
        "category": "beasiswa",
        "target_sdg4": "Target 4.5 (Kesetaraan Gender & Akses Rentan)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://example.org/sdg4-kebijakan-s2",
        "description": (
            "Beasiswa penuh jenjang magister/doktoral bagi pegiat akses "
            "pendidikan merata."
        ),
    },
    {
        "title": "Beasiswa Van Deventer-Maas Indonesia (VDMI)",
        "provider": "Yayasan Van Deventer-Maas Indonesia",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": (
            "Target 4.3 (Akses Pendidikan Tinggi & Vokasi) & "
            "Target 4.4 (Keterampilan Kepemimpinan & Karier)"
        ),
        "level": "d3_d4_s1",
        "cost": "uang_saku_800rb_per_bulan",
        "deadline_year": 2026,
        "url": "https://vandeventermaas.or.id",
        "description": (
            "Beasiswa khusus mahasiswa D3 semester 2-4 serta S1/D4 dari keluarga "
            "kurang mampu dengan IPK minimal 3,00. Manfaat mencakup uang saku "
            "Rp800.000/bulan, bonus TOEFL, serta pelatihan Capacity Building gratis "
            "(kepemimpinan, komunikasi, dan persiapan karier)."
        ),
    },
    {
        "title": "Digital Talent Scholarship (DTS) Komdigi",
        "provider": "Kementerian Komunikasi dan Digital (Komdigi)",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": (
            "Target 4.3 (Akses Pendidikan Vokasi & Keterampilan) & "
            "Target 4.4 (Keterampilan Teknis, Digital & Siap Kerja)"
        ),
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://komdigi.go.id",
        "description": (
            "Beasiswa pelatihan dan sertifikasi keterampilan digital daring "
            "(self-paced) bagi mahasiswa vokasi, perguruan tinggi, lulusan "
            "SMA/SMK, maupun umum. Mencakup berbagai akademi dan topik siap "
            "kerja seperti Google Cybersecurity, Associate Network Administrator, "
            "dan Literasi AI dengan batas pendaftaran hingga 31 Desember 2026."
        ),
    },
    {
        "title": "EON JW Scholarship",
        "provider": "PT Eonchemicals Putra",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Terjangkau)",
        "level": "s1_d4",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://eonchemicals.com",
        "description": (
            "Program beasiswa CSR untuk calon mahasiswa baru jenjang S1/D4 "
            "dengan dukungan dana pendidikan dan biaya hidup hingga Rp200 juta "
            "selama 4 tahun."
        ),
    },
    {
        "title": "Beasiswa Meraih Mimpi Bersama Yurbi 2027",
        "provider": "LAZ Yurbi Shadaqat",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Menengah, Vokasi & Pendidikan Tinggi)",
        "level": "sma_smk_ma_d3_d4_s1_s2",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://yurbishadaqat.org/program/beasiswa",
        "description": (
            "Program bantuan pendidikan dari LAZ Yurbi Shadaqat bagi pelajar "
            "SMA/SMK/MA serta mahasiswa D3/D4/S1/S2. Bertujuan mendukung "
            "keberlanjutan pendidikan generasi muda. Pendaftaran dibuka "
            "14-30 November 2026 melalui website resmi LAZ Yurbi Shadaqat."
        ),
    },
    {
        "title": "AI Camp powered by DBS Foundation 2027",
        "provider": "DBS Foundation bekerja sama dengan Dicoding",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Digital, Teknologi, dan Kesiapan Kerja)",
        "level": "d3_d4_s1",
        "cost": "pelatihan_ai_100_persen_gratis_dan_beasiswa_kelas_lanjutan",
        "deadline_year": 2027,
        "url": "https://go.dbs.com/dbsfaicamp",
        "description": (
            "Program beasiswa dan pelatihan teknologi digital kerja sama DBS "
            "Foundation & Dicoding. Terbuka bagi mahasiswa aktif D3/D4/S1 seluruh "
            "jurusan di Indonesia. Mencakup AI, Python, Data Science, Machine "
            "Learning, soft skills, literasi keuangan, sertifikat kompetensi, "
            "Capstone Project, dan Hackathon. Pendaftaran 20 November 2026 – "
            "31 Januari 2027."
        ),
    },
    {
        "title": "M Scholarship Batch 3 2026",
        "provider": "M Foundation - M Corp Indonesia",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": (
            "Target 4.4 (Keterampilan Kepemimpinan, Pengembangan Diri, "
            "dan Kesiapan Karier)"
        ),
        "level": "d3_d4_s1",
        "cost": "uang_saku_750rb_per_bulan",
        "deadline_year": 2026,
        "url": "https://bit.ly/MScholarshipBatch3",
        "description": (
            "Beasiswa pendidikan dan pembinaan karakter bagi mahasiswa aktif "
            "D3/D4/S1 minimal semester 3 dari perguruan tinggi di wilayah Sumatera. "
            "Memberikan Rp750.000/bulan, pelatihan kepemimpinan, coaching, mentoring, "
            "dan Social Innovation Project (pendanaan hingga Rp8.000.000/kelompok). "
            "Pendaftaran 12 Oktober – 15 November 2026."
        ),
    },
    {
        "title": "Beasiswa Sobat Bumi Pertamina",
        "provider": "Pertamina Foundation",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi yang Terjangkau dan Berkualitas)",
        "level": "d3_d4_s1",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://pertaminafoundation.org",
        "description": (
            "Bantuan biaya pendidikan (UKT/SPP), tunjangan biaya hidup, pembinaan "
            "kepemimpinan, serta program aksi peduli lingkungan bagi mahasiswa aktif "
            "jenjang D3, D4, dan S1 di perguruan tinggi mitra Pertamina Foundation."
        ),
    },
    {
        "title": "Beasiswa PIJAK 2027",
        "provider": "IBM SkillsBuild bekerja sama dengan Dicoding Indonesia",
        "category": "beasiswa_dan_pelatihan_teknologi",
        "target_sdg4": "Target 4.4 (Keterampilan AI, Pemrograman, dan Kompetensi Digital)",
        "level": "d1_d2_d3_d4_s1",
        "cost": "pelatihan_teknologi_gratis",
        "deadline_year": 2026,
        "url": "https://sites.dicoding.com/pijak",
        "description": (
            "Program pelatihan teknologi kolaborasi IBM SkillsBuild & Dicoding. "
            "Menyediakan pembelajaran AI, pemrograman, dan keterampilan digital. "
            "Tersedia jalur Beasiswa Pemula dan Beasiswa Intensif melalui seleksi. "
            "Pembelajaran online via IBM SkillsBuild & Dicoding hingga 31 Desember 2026."
        ),
    },
    {
        "title": "Samsung Innovation Campus Batch 8 2026/2027",
        "provider": "Samsung Electronics Indonesia",
        "category": "beasiswa_dan_pelatihan_teknologi",
        "target_sdg4": "Target 4.4 (Keterampilan Digital, IoT, AI, dan Pemrograman)",
        "level": "d3_d4_s1",
        "cost": "pelatihan_100_persen_gratis",
        "deadline_year": 2026,
        "url": "https://www.samsung.com/id/campaign/innovationcampus/",
        "description": (
            "Program pelatihan teknologi mempelajari Coding, AI, dan IoT. Peserta "
            "mendapatkan pembelajaran pemrograman, praktik sensor & hardware, IoT kit, "
            "bimbingan mentor, dan kesempatan membuat prototype teknologi. "
            "Pelaksanaan berlangsung hingga Maret 2027."
        ),
    },
    {
        "title": "Beasiswa LPDP (Lembaga Pengelola Dana Pendidikan)",
        "provider": "Kementerian Keuangan RI (LPDP)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Berkualitas) & Target 4.5 (Kesetaraan Akses)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://beasiswalpdp.kemenkeu.go.id",
        "description": (
            "Program beasiswa penuh pemerintah Indonesia untuk jenjang Magister (S2) "
            "dan Doktor (S3) di perguruan tinggi dalam dan luar negeri, mencakup biaya "
            "pendidikan, tunjangan hidup, transportasi, dan riset."
        ),
    },
    {
        "title": "Kartu Indonesia Pintar (KIP) Kuliah",
        "provider": "Kementerian Pendidikan Tinggi, Sains, dan Teknologi RI",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi & Vokasi Terjangkau)",
        "level": "d3_d4_s1",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://kip-kuliah.kemdikbud.go.id",
        "description": (
            "Bantuan biaya pendidikan dan biaya hidup dari pemerintah bagi lulusan "
            "SMA/SMK/MA berprestasi dengan keterbatasan ekonomi untuk melanjutkan "
            "kuliah pada jenjang D3, D4, maupun S1."
        ),
    },
    {
        "title": "Beasiswa Unggulan Kemendikdasmen",
        "provider": "Kementerian Pendidikan Dasar dan Menengah RI",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Setara) & Target 4.5 (Inklusivitas)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://beasiswaunggulan.kemendikdasmen.go.id",
        "description": (
            "Beasiswa pemerintah untuk masyarakat berprestasi, penyandang disabilitas, "
            "serta pegawai kementerian guna melanjutkan studi jenjang S1, S2, dan S3 "
            "di perguruan tinggi dalam maupun luar negeri."
        ),
    },
    {
        "title": "Beasiswa Pendidikan Indonesia (BPI)",
        "provider": "Kemendikdasmen bekerja sama dengan LPDP",
        "category": "beasiswa",
        "target_sdg4": "Target 4.c (Kualifikasi & Pelatihan Guru) & Target 4.3 (Pendidikan Tinggi)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://beasiswa.kemendikdasmen.go.id",
        "description": (
            "Program beasiswa bergelar pemerintah untuk meningkatkan kualifikasi "
            "pendidik, tenaga kependidikan, pelaku budaya, dan calon guru pada "
            "jenjang S1, S2, dan S3 di dalam maupun luar negeri."
        ),
    },
    {
        "title": "Beasiswa Indonesia Maju (BIM)",
        "provider": "Kementerian Pendidikan Tinggi, Sains, dan Teknologi RI",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.4 (Talenta Riset & Inovasi)",
        "level": "s1",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://bim.kemdiktisaintek.go.id",
        "description": (
            "Program beasiswa bergelar dan non-gelar bagi peserta didik maupun "
            "lulusan berprestasi tingkat nasional dan internasional untuk menempuh "
            "studi Sarjana (S1) di perguruan tinggi terkemuka dalam dan luar negeri."
        ),
    },
    {
        "title": "Beasiswa Indonesia Bangkit (BIB) Kemenag-LPDP",
        "provider": "Kementerian Agama RI & LPDP",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Merata) & Target 4.c (Pendidik)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://pendaftaran-beasiswa.kemenag.go.id",
        "description": (
            "Kolaborasi Kementerian Agama dan LPDP yang memberikan beasiswa penuh "
            "jenjang S1, S2, dan S3 bagi santri, guru, dosen, alumni madrasah/PTKI, "
            "serta masyarakat umum di bidang keagamaan dan sains."
        ),
    },
    {
        "title": "Djarum Beasiswa Plus",
        "provider": "Djarum Foundation",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Kepemimpinan & Soft Skills) & Target 4.3",
        "level": "d4",
        "cost": "uang_saku",
        "deadline_year": 2026,
        "url": "https://djarumbeasiswaplus.org",
        "description": (
            "Beasiswa prestasi bagi mahasiswa S1/D4 semester 4 di perguruan tinggi "
            "mitra berupa dana pendidikan selama satu tahun disertai pelatihan "
            "soft skills kepemimpinan, character building, dan nation building."
        ),
    },
    {
        "title": "Program Beasiswa Kepemimpinan TELADAN",
        "provider": "Tanoto Foundation",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.4 (Kesiapan Karier)",
        "level": "s1",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://www.tanotofoundation.org",
        "description": (
            "Program pengembangan kepemimpinan terstruktur dan dukungan biaya kuliah "
            "serta tunjangan hidup bagi mahasiswa S1 di perguruan tinggi mitra "
            "Tanoto Foundation untuk membentuk pemimpin masa depan."
        ),
    },
    {
        "title": "Beasiswa Bakti BCA",
        "provider": "PT Bank Central Asia Tbk",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.4 (Kesiapan Kerja)",
        "level": "s1",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://www.bca.co.id",
        "description": (
            "Program beasiswa CSR Bank BCA untuk mahasiswa aktif jenjang S1 berupa "
            "bantuan biaya pendidikan dan uang saku serta program pengembangan diri, "
            "mentoring, dan pelatihan kesiapan masuk dunia kerja."
        ),
    },
    {
        "title": "Beasiswa Yayasan Karya Salemba Empat (KSE)",
        "provider": "Yayasan Karya Salemba Empat",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.4 (Kewirausahaan)",
        "level": "d4",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://www.beasiswa.or.id",
        "description": (
            "Bantuan biaya pendidikan dan tunjangan rutin bagi mahasiswa S1/D4 di "
            "perguruan tinggi negeri mitra KSE, dilengkapi pelatihan kepemimpinan, "
            "kewirausahaan sosial, dan pembinaan karier."
        ),
    },
    {
        "title": "Program Beasiswa CIMB Niaga",
        "provider": "PT Bank CIMB Niaga Tbk",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.4 (Kompetensi Digital & Karier)",
        "level": "s1",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://www.cimbniaga.co.id",
        "description": (
            "Beasiswa bagi mahasiswa S1 berprestasi di Indonesia yang mencakup bantuan "
            "biaya kuliah, biaya penyusunan skripsi, serta pelatihan pengembangan diri "
            "melalui komunitas Kejar Mimpi CIMB Niaga."
        ),
    },
    {
        "title": "Beasiswa Bank Indonesia (Generasi Baru Indonesia / GenBI)",
        "provider": "Bank Indonesia",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Pendidikan Vokasi & Tinggi) & Target 4.4 (Kepemimpinan)",
        "level": "d3_d4_s1",
        "cost": "uang_saku",
        "deadline_year": 2026,
        "url": "https://www.bi.go.id",
        "description": (
            "Bantuan biaya pendidikan dari Bank Indonesia untuk mahasiswa D3, D4, "
            "dan S1 di perguruan tinggi mitra, sekaligus pembinaan kepemimpinan, "
            "literasi ekonomi, dan pengabdian masyarakat melalui komunitas GenBI."
        ),
    },
    {
        "title": "Paragon Scholarship Program",
        "provider": "PT Paragon Technology and Innovation",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.4 (Inovasi & Karier)",
        "level": "d3_d4_s1",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://www.paragon-innovation.com",
        "description": (
            "Program beasiswa inovasi dan keberlanjutan bagi mahasiswa D3/D4/S1 "
            "berupa dukungan finansial pendidikan, pelatihan pengembangan kompetensi, "
            "proyek sosial, dan pendampingan karier bersama ParagonCorp."
        ),
    },
    {
        "title": "Beasiswa Cendekia BAZNAS",
        "provider": "Badan Amil Zakat Nasional (BAZNAS)",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Merata) & Target 4.5 (Keadilan Akses)",
        "level": "d4",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://beasiswa.baznas.go.id",
        "description": (
            "Bantuan subsidi UKT/SPP dan pembinaan karakter bagi mahasiswa S1/D4 "
            "di kampus mitra dalam negeri maupun mahasiswa Indonesia di luar negeri "
            "dari keluarga kurang mampu dan berprestasi."
        ),
    },
    {
        "title": "Beasiswa Etos ID (Dompet Dhuafa)",
        "provider": "Dompet Dhuafa Pendidikan",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.5 (Kesetaraan Akses)",
        "level": "s1",
        "cost": "uang_saku",
        "deadline_year": 2026,
        "url": "https://etos-id.net",
        "description": (
            "Program investasi SDM strategis berupa uang saku bulanan, asrama, "
            "serta pembinaan kepemimpinan dan pemberdayaan masyarakat bagi mahasiswa "
            "S1 berprestasi dari keluarga prasejahtera di PTN mitra."
        ),
    },
    {
        "title": "Beasiswa Rumah Zakat (Beasiswa Juara)",
        "provider": "Rumah Zakat Indonesia",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.1 (Pendidikan Dasar & Menengah) & Target 4.3 (Pendidikan Tinggi)",
        "level": "sma_smk_ma_d3_d4_s1_s2",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://www.rumahzakat.org",
        "description": (
            "Bantuan pendidikan bulanan dan pendampingan prestasi bagi pelajar "
            "hingga mahasiswa kurang mampu di berbagai wilayah Indonesia agar tetap "
            "dapat menuntaskan pendidikan berkualitas."
        ),
    },
    {
        "title": "Bright Scholarship YBM BRILiaN",
        "provider": "Yayasan Baitul Maal BRILiaN",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.4 (Kepemimpinan & Kemandirian)",
        "level": "s1",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://brilianscholarship.id",
        "description": (
            "Program beasiswa penuh bagi mahasiswa PTN jenjang S1 berupa bantuan UKT, "
            "uang saku bulanan, fasilitas asrama, serta pembinaan kepemimpinan, "
            "kompetensi akademik, dan pemberdayaan sosial."
        ),
    },
    {
        "title": "GrabScholar (Grab Indonesia & BenihBaik)",
        "provider": "Grab Indonesia bekerja sama dengan BenihBaik.com",
        "category": "beasiswa",
        "target_sdg4": "Target 4.1 (Pendidikan Dasar-Menengah) & Target 4.3 (Pendidikan Tinggi)",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://www.benihbaik.com",
        "description": (
            "Program beasiswa bagi siswa SD, SMP, SMA/SMK, serta mahasiswa S1/D4 "
            "untuk masyarakat umum maupun keluarga mitra Grab berupa bantuan biaya "
            "pendidikan dan biaya hidup."
        ),
    },
    {
        "title": "Beasiswa DJITU (Yayasan Khouw Kalbe)",
        "provider": "Yayasan Khouw Kalbe",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.5 (Kesetaraan Gender) & Target 4.3 (Akses Pendidikan Tinggi)",
        "level": "d3_d4_s1",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://yayasankhouwkalbe.org",
        "description": (
            "Beasiswa khusus bagi mahasiswi muda Indonesia dari wilayah target untuk "
            "jenjang D3/D4/S1, meliputi bantuan biaya kuliah, tunjangan penelitian, "
            "dan pelatihan kepemimpinan perempuan."
        ),
    },
    {
        "title": "Beasiswa Rumah Kepemimpinan",
        "provider": "Yayasan Rumah Kepemimpinan",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.4 (Keterampilan Kepemimpinan)",
        "level": "s1",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://rumahkepemimpinan.org",
        "description": (
            "Program pembinaan asrama intensif, uang saku, pelatihan kepemimpinan, "
            "komunikasi, serta proyek kontribusi sosial bagi mahasiswa S1 berprestasi "
            "dari perguruan tinggi terkemuka di Indonesia."
        ),
    },
    {
        "title": "Beasiswa Aktivis Nusantara (Bakti Nusa)",
        "provider": "Dompet Dhuafa Pendidikan / GREAT Edunesia",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.4 (Kepemimpinan & Kesiapan Karier) & Target 4.7 (Kewargaan)",
        "level": "s1",
        "cost": "uang_saku",
        "deadline_year": 2026,
        "url": "https://www.baktinusa.id",
        "description": (
            "Program pengembangan kepemimpinan bagi aktivis mahasiswa S1 semester 7 "
            "berupa dukungan biaya tugas akhir, uang saku, mentoring tokoh nasional, "
            "dan pengabdian masyarakat."
        ),
    },
    {
        "title": "Jabar Future Leaders Scholarship (JFLS)",
        "provider": "Pemerintah Provinsi Jawa Barat",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Merata)",
        "level": "d3_d4_s1_s2",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://beasiswa-jfl.jabarprov.go.id",
        "description": (
            "Program bantuan biaya pendidikan tinggi dari Pemprov Jawa Barat untuk "
            "mahasiswa berprestasi akademik maupun non-akademik asal Jawa Barat "
            "pada jenjang D3, D4, S1, hingga S2."
        ),
    },
    {
        "title": "Kartu Jakarta Mahasiswa Unggul (KJMU)",
        "provider": "Pemerintah Provinsi DKI Jakarta",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi Terjangkau) & Target 4.5 (Akses Rentan)",
        "level": "d3_d4_s1",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://p4op.pusdatinpendidikan.id/kjmu",
        "description": (
            "Program bantuan biaya peningkatan mutu pendidikan bagi calon mahasiswa "
            "atau mahasiswa dari keluarga tidak mampu berdomisili DKI Jakarta yang "
            "diterima di PTN/PTS mitra."
        ),
    },
    {
        "title": "Beasiswa Perintis Rumah Amal Salman ITB",
        "provider": "Rumah Amal Salman ITB",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.5 (Kesetaraan Akses)",
        "level": "sma_smk",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://rumahamal.org/",
        "description": (
            "Program bimbingan intensif persiapan masuk PTN dan bantuan beasiswa "
            "kuliah bagi siswa SMA/SMK/MA berprestasi dari keluarga prasejahtera "
            "di seluruh Indonesia."
        ),
    },
    {
        "title": "Chevening Scholarships Indonesia",
        "provider": "Pemerintah Inggris (FCDO)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi Global) & Target 4.4 (Kepemimpinan)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.chevening.org/scholarship/indonesia",
        "description": (
            "Beasiswa penuh Pemerintah Inggris untuk menempuh studi Magister (S2) "
            "berdurasi satu tahun di universitas Inggris bagi calon pemimpin Indonesia, "
            "mencakup biaya kuliah, tunjangan hidup, dan tiket pesawat."
        ),
    },
    {
        "title": "Australia Awards Scholarships (AAS) Indonesia",
        "provider": "Pemerintah Australia (DFAT)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.5 (Inklusivitas & Gender)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.australiaawardsindonesia.org",
        "description": (
            "Beasiswa bergengsi Pemerintah Australia untuk warga Indonesia jenjang "
            "Magister (S2) dan Doktor (S3) guna mendukung pembangunan berkelanjutan, "
            "mencakup pelatihan prakeberangkatan, biaya kuliah, dan biaya hidup."
        ),
    },
    {
        "title": "Fulbright Scholarship Program (AMINEF)",
        "provider": "Pemerintah Amerika Serikat & AMINEF",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.7 (Kolaborasi Global)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://aminef.or.id",
        "description": (
            "Beasiswa penuh dari Pemerintah AS yang dikelola AMINEF bagi warga "
            "Indonesia untuk studi S2 dan S3 serta program riset di universitas "
            "terkemuka Amerika Serikat."
        ),
    },
    {
        "title": "MEXT Scholarship (Monbukagakusho) Jepang",
        "provider": "Kementerian Pendidikan, Kebudayaan, Olahraga, Sains, dan Teknologi Jepang",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Vokasi & Tinggi Global)",
        "level": "d2_d3_s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.id.emb-japan.go.jp",
        "description": (
            "Beasiswa penuh Pemerintah Jepang melalui Kedubes Jepang untuk jenjang "
            "Kosen/Senshu (D2/D3), S1, S2, dan S3, mencakup pembebasan biaya kuliah, "
            "tunjangan bulanan, dan tiket pulang-pergi."
        ),
    },
    {
        "title": "Global Korea Scholarship (GKS)",
        "provider": "National Institute for International Education (NIIED) Korea Selatan",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Global)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.studyinkorea.go.kr",
        "description": (
            "Beasiswa penuh Pemerintah Korea Selatan untuk pelajar internasional "
            "jenjang S1, S2, dan S3, mencakup kursus bahasa Korea selama satu tahun, "
            "biaya kuliah, tunjangan hidup, asuransi, dan tiket pesawat."
        ),
    },
    {
        "title": "Erasmus+ Erasmus Mundus Joint Masters",
        "provider": "Komisi Eropa (Uni Eropa)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi Global) & Target 4.7 (Lintas Budaya)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://erasmus-plus.ec.europa.eu",
        "description": (
            "Beasiswa penuh Uni Eropa untuk program Magister gabungan di beberapa "
            "universitas negara Eropa sekaligus, menanggung biaya kuliah penuh, "
            "tunjangan hidup bulanan, asuransi, dan biaya perjalanan."
        ),
    },
    {
        "title": "DAAD Scholarships Jerman (EPOS & Riset)",
        "provider": "German Academic Exchange Service (DAAD)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.4 (Keahlian Riset & Industri)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.daad.id",
        "description": (
            "Beasiswa Pemerintah Jerman melalui DAAD untuk studi pascasarjana S2, "
            "S3, dan program riset bagi lulusan negara berkembang termasuk Indonesia, "
            "mencakup tunjangan bulanan, asuransi, dan biaya perjalanan."
        ),
    },
    {
        "title": "Türkiye Bursları (Beasiswa Pemerintah Turki)",
        "provider": "Pemerintah Republik Türkiye (YTB)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Global)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://www.turkiyeburslari.gov.tr",
        "description": (
            "Beasiswa penuh Pemerintah Turki untuk jenjang S1, S2, dan S3 di "
            "universitas negeri Turki, mencakup biaya kuliah, asrama, kursus bahasa "
            "Turki, asuransi kesehatan, uang saku, dan tiket pesawat."
        ),
    },
    {
        "title": "Manaaki New Zealand Scholarships",
        "provider": "Kementerian Luar Negeri dan Perdagangan Selandia Baru",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.7 (Pembangunan Berkelanjutan)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.nzscholarships.govt.nz",
        "description": (
            "Beasiswa penuh Pemerintah Selandia Baru bagi warga negara mitra Asia "
            "Pasifik termasuk Indonesia untuk jenjang S2 dan S3 pada bidang strategis "
            "seperti perubahan iklim, energi terbarukan, dan tata kelola."
        ),
    },
    {
        "title": "Stipendium Hungaricum Scholarship",
        "provider": "Pemerintah Hungaria & Tempus Public Foundation",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Internasional)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://stipendiumhungaricum.hu",
        "description": (
            "Program beasiswa penuh Pemerintah Hungaria untuk pelajar Indonesia pada "
            "jenjang S1, S2, S3, dan program persiapan bahasa, meliputi bebas uang "
            "kuliah, tunjangan hidup, asrama, dan asuransi kesehatan."
        ),
    },
    {
        "title": "Gates Cambridge Scholarship",
        "provider": "Bill & Melinda Gates Foundation & University of Cambridge",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.7 (Dampak Sosial Global)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.gatescambridge.org",
        "description": (
            "Beasiswa penuh sangat selektif untuk pelamar internasional di luar "
            "Inggris guna menempuh studi pascasarjana S2 atau PhD di University of "
            "Cambridge, menanggung biaya kuliah dan tunjangan hidup penuh."
        ),
    },
    {
        "title": "Knight-Hennessy Scholars (Stanford University)",
        "provider": "Stanford University",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.4 (Kepemimpinan Multidisiplin)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://knight-hennessy.stanford.edu",
        "description": (
            "Beasiswa pascasarjana multidisiplin di Stanford University bagi calon "
            "pemimpin global untuk program Master, PhD, MD, atau JD dengan cakupan "
            "biaya kuliah penuh dan tunjangan hidup."
        ),
    },
    {
        "title": "France Excellence Eiffel Scholarship",
        "provider": "Kementerian Eropa dan Luar Negeri Prancis (Campus France)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Internasional)",
        "level": "s2_s3",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2027,
        "url": "https://www.campusfrance.org/en/france-excellence-eiffel-scholarship-program",
        "description": (
            "Program beasiswa unggulan Pemerintah Prancis untuk mahasiswa internasional "
            "berprestasi jenjang Master dan Doktor di bidang sains, teknik, hukum, "
            "ekonomi, dan ilmu politik."
        ),
    },
    {
        "title": "Chinese Government Scholarship (CSC)",
        "provider": "China Scholarship Council (Pemerintah Tiongkok)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Global)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://www.campuschina.org",
        "description": (
            "Beasiswa penuh Pemerintah Republik Rakyat Tiongkok bagi mahasiswa "
            "internasional jenjang S1, S2, dan S3 di universitas mitra Tiongkok, "
            "mencakup biaya kuliah, akomodasi, asuransi, dan tunjangan bulanan."
        ),
    },
    {
        "title": "TaiwanICDF Higher Education Scholarship",
        "provider": "Taiwan International Cooperation and Development Fund",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.7 (Pembangunan Berkelanjutan)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://www.icdf.org.tw",
        "description": (
            "Beasiswa penuh dari TaiwanICDF untuk mahasiswa dari negara mitra "
            "termasuk Indonesia pada jenjang S1, S2, dan S3 berbahasa Inggris, "
            "mencakup kuliah, asrama, buku, tiket pesawat, dan uang saku."
        ),
    },
    {
        "title": "Swedish Institute Scholarships for Global Professionals (SISGP)",
        "provider": "Swedish Institute (Pemerintah Swedia)",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi) & Target 4.7 (Pembangunan Berkelanjutan)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://si.se/en/apply/scholarships/",
        "description": (
            "Beasiswa penuh Pemerintah Swedia untuk profesional berpengalaman kerja "
            "dari negara terpilih termasuk Indonesia yang ingin menempuh program "
            "Magister penuh waktu di universitas Swedia."
        ),
    },
    {
        "title": "Swiss Government Excellence Scholarships",
        "provider": "Federal Commission for Scholarships (FCS) Swiss",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi & Riset Global)",
        "level": "s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.sbfi.admin.ch",
        "description": (
            "Beasiswa Pemerintah Konfederasi Swiss bagi peneliti muda dan seniman "
            "pascasarjana asal Indonesia untuk program riset doktoral, postdoktoral, "
            "atau magister seni di perguruan tinggi negeri Swiss."
        ),
    },
    {
        "title": "Jardine Scholarship",
        "provider": "The Jardine Foundation",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Pendidikan Tinggi Global) & Target 4.4 (Kepemimpinan)",
        "level": "s1_s2_s3",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.jardine-foundation.org",
        "description": (
            "Beasiswa penuh untuk pelajar berprestasi dari Asia termasuk Indonesia "
            "guna menempuh studi sarjana dan pascasarjana di kolese terpilih pada "
            "University of Oxford dan University of Cambridge."
        ),
    },
    {
        "title": "Mitsui Bussan Scholarship Program for Indonesia",
        "provider": "Mitsui & Co., Ltd.",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi) & Target 4.4 (Kompetensi Global)",
        "level": "sma_smk",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://www.mbkscholarship-id.com/",
        "description": (
            "Beasiswa penuh berdurasi 5,5 tahun bagi lulusan SMA/SMK/MA berprestasi "
            "asal Indonesia untuk mempelajari bahasa Jepang dan menempuh gelar S1 "
            "di universitas terkemuka di Jepang."
        ),
    },
    {
        "title": "Brunei Darussalam Government Scholarship (BDGS)",
        "provider": "Kementerian Luar Negeri Brunei Darussalam",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi & Diploma Regional)",
        "level": "d3_d4_s1_s2",
        "cost": "gratis_penuh",
        "deadline_year": 2027,
        "url": "https://www.mfa.gov.bn/Pages/online-bdgs.aspx",
        "description": (
            "Beasiswa penuh Pemerintah Brunei Darussalam untuk jenjang Diploma, S1, "
            "dan S2 di universitas negeri Brunei (UBD, UNISSA, UTB, Politeknik Brunei) "
            "mencakup biaya kuliah, asrama, tunjangan, dan tiket pesawat."
        ),
    },
    {
        "title": "Open Doors Russian Government Scholarship",
        "provider": "Association Global Universities & Pemerintah Federasi Rusia",
        "category": "beasiswa",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi & Riset Global)",
        "level": "s1_s2_s3",
        "cost": "gratis_beasiswa_penuh",
        "deadline_year": 2026,
        "url": "https://od.globaluni.ru/en/",
        "description": (
            "Kompetisi beasiswa internasional Pemerintah Rusia untuk pembebasan biaya "
            "kuliah penuh serta tunjangan bulanan pada jenjang Sarjana, Magister, "
            "Doktor, dan Postdoktoral di universitas riset terkemuka Rusia."
        ),
    },
    {
        "title": "Program Kartu Prakerja",
        "provider": "Kementerian Koordinator Bidang Perekonomian RI",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Kerja & Kewirausahaan) & Target 4.6",
        "level": "sma_smk_umum",
        "cost": "bantuan_pendidikan",
        "deadline_year": 2026,
        "url": "https://www.prakerja.go.id",
        "description": (
            "Program pengembangan kompetensi kerja dan kewirausahaan bagi pencari "
            "kerja, pekerja terdampak PHK, maupun pelaku UMKM berupa saldo biaya "
            "pelatihan bersertifikat dan insentif pascapelatihan."
        ),
    },
    {
        "title": "Bangkit Academy (Google, GoTo, Traveloka)",
        "provider": "Google, GoTo, Traveloka & Kemdiktisaintek",
        "category": "beasiswa_dan_pelatihan_teknologi",
        "target_sdg4": "Target 4.4 (Keterampilan Digital, AI, Cloud & Mobile)",
        "level": "d3_d4_s1",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://grow.google/intl/id_id/",
        "description": (
            "Program kesiapan karier teknologi intensif gratis bagi mahasiswa di "
            "Indonesia dengan tiga alur belajar: Machine Learning, Cloud Computing, "
            "dan Mobile Development menuju sertifikasi global."
        ),
    },
    {
        "title": "IDCamp (Indosat Ooredoo Hutchison Digital Camp)",
        "provider": "Indosat Ooredoo Hutchison & Dicoding",
        "category": "beasiswa_dan_pelatihan_teknologi",
        "target_sdg4": "Target 4.4 (Keterampilan Pemrograman, AI & Data) & Target 4.5",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://idcamp.ioh.co.id",
        "description": (
            "Program beasiswa belajar pemrograman daring gratis bagi talenta digital "
            "Indonesia termasuk penyandang disabilitas di alur Android, Front-End, "
            "Back-End, Data Science, AI, dan Keamanan Siber."
        ),
    },
    {
        "title": "Skillhub Kemnaker (Pelatihan Vokasi Nasional / BLK)",
        "provider": "Kementerian Ketenagakerjaan RI",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Teknis, Vokasi & Ketenagakerjaan)",
        "level": "umum_vokasi",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://skillhub.kemnaker.go.id",
        "description": (
            "Portal resmi pelatihan vokasi nasional berbasis kompetensi di Balai "
            "Latihan Kerja (BLK) seluruh Indonesia untuk peningkatan keterampilan "
            "teknis, sertifikasi profesi, dan kesiapan kerja."
        ),
    },
    {
        "title": "Skilvul Beasiswa & Pelatihan Digital",
        "provider": "Skilvul Indonesia",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Digital, UI/UX & Web Development)",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "gratis_bersyarat",
        "deadline_year": 2026,
        "url": "https://skilvul.com",
        "description": (
            "Platform pelatihan teknologi di Indonesia yang menyediakan kelas gratis "
            "serta program beasiswa pelatihan UI/UX Design, Web Development, Data, "
            "dan Python bersertifikat untuk pelajar hingga umum."
        ),
    },
    {
        "title": "AWS Skill Builder (Free Cloud Training)",
        "provider": "Amazon Web Services (AWS)",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Cloud Computing & Teknologi)",
        "level": "umum_vokasi",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://skillbuilder.aws",
        "description": (
            "Platform pembelajaran daring resmi dari AWS yang menyediakan ratusan "
            "kursus gratis seputar cloud computing, arsitektur sistem, keamanan "
            "cloud, serta persiapan sertifikasi AWS."
        ),
    },
    {
        "title": "Cisco Networking Academy (NetAcad)",
        "provider": "Cisco Systems",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Jaringan, Keamanan Siber & IoT)",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://www.netacad.com",
        "description": (
            "Program pendidikan global gratis dari Cisco yang menawarkan kursus "
            "mandiri dan instruktur di bidang jaringan komputer, cybersecurity, "
            "Python, Linux, dan Internet of Things (IoT)."
        ),
    },
    {
        "title": "freeCodeCamp (Kurikulum Coding & Sertifikasi Gratis)",
        "provider": "freeCodeCamp.org",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Pemrograman & Literasi Digital)",
        "level": "umum_vokasi",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.freecodecamp.org",
        "description": (
            "Organisasi nirlaba global yang menyediakan kurikulum belajar coding "
            "interaktif 100% gratis beserta sertifikat terverifikasi di bidang Web, "
            "JavaScript, Python, Data Analysis, dan Machine Learning."
        ),
    },
    {
        "title": "Google Career Certificates",
        "provider": "Google (Grow with Google)",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Digital & Kesiapan Kerja)",
        "level": "umum_vokasi",
        "cost": "gratis_bersyarat",
        "deadline_year": 2026,
        "url": "https://grow.google/certificates",
        "description": (
            "Program sertifikasi keahlian siap kerja dari Google di bidang Data "
            "Analytics, IT Support, UX Design, Cybersecurity, dan Project Management "
            "dengan akses beasiswa melalui mitra pelatihan lokal."
        ),
    },
    {
        "title": "Microsoft Learn (Pelatihan Cloud & AI Gratis)",
        "provider": "Microsoft",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Digital, Cloud Azure & AI)",
        "level": "umum_vokasi",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://learn.microsoft.com",
        "description": (
            "Platform pelatihan resmi gratis dari Microsoft dengan modul interaktif "
            "dan sandbox laboratorium untuk mempelajari Azure, AI Generatif, Power BI, "
            "pengembangan perangkat lunak, dan persiapan sertifikasi."
        ),
    },
    {
        "title": "IBM SkillsBuild (Kredensial Digital Gratis)",
        "provider": "IBM",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan AI, Cybersecurity & Data Analytics)",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://skillsbuild.org",
        "description": (
            "Program pelatihan daring gratis dari IBM bagi pelajar, mahasiswa, dan "
            "pencari kerja untuk mempelajari Artificial Intelligence, keamanan siber, "
            "cloud, dan keterampilan kerja lengkap dengan lencana digital."
        ),
    },
    {
        "title": "Harvard CS50x (Introduction to Computer Science)",
        "provider": "Harvard University (via CS50 & edX)",
        "category": "pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pembelajaran Terbuka) & Target 4.4 (Ilmu Komputer)",
        "level": "umum_vokasi",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://cs50.harvard.edu",
        "description": (
            "Kuliah terbuka gratis dari Harvard University yang mengajarkan dasar "
            "ilmu komputer, algoritma, C, Python, SQL, HTML/CSS, dan JavaScript "
            "secara mandiri dengan sertifikat gratis dari CS50."
        ),
    },
    {
        "title": "Oracle Academy (Kurikulum Java, Database & Cloud)",
        "provider": "Oracle Corporation",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Teknis Basis Data & Pemrograman)",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://academy.oracle.com",
        "description": (
            "Program filantropi pendidikan global dari Oracle yang menyediakan "
            "kurikulum gratis Java, SQL/Database, Cloud Infrastructure, dan jalur "
            "persiapan sertifikasi profesional bagi pelajar dan pendidik."
        ),
    },
    {
        "title": "RevoU Mini Course (Data, Marketing & Software)",
        "provider": "RevoU Indonesia",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Digital & Kesiapan Industri)",
        "level": "umum_vokasi",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://www.revou.co",
        "description": (
            "Kursus intensif singkat gratis berdurasi 1–2 minggu bersama praktisi "
            "industri di bidang Data Analytics, Digital Marketing, Product Management, "
            "dan Software Engineering disertai sertifikat penyelesaian."
        ),
    },
    {
        "title": "Kaggle Learn (Micro-Courses Data Science & AI)",
        "provider": "Kaggle (Google LLC)",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Data Science, Python & Machine Learning)",
        "level": "umum_vokasi",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.kaggle.com/learn",
        "description": (
            "Platform mikro-kursus gratis berbasis notebook interaktif untuk belajar "
            "Python, Pandas, SQL, Visualisasi Data, Machine Learning, dan Deep "
            "Learning lengkap dengan sertifikat penyelesaian."
        ),
    },
    {
        "title": "Khan Academy (Pendidikan Dasar, STEM & Literasi Gratis)",
        "provider": "Khan Academy",
        "category": "pelatihan",
        "target_sdg4": "Target 4.1 (Pendidikan Dasar & Menengah) & Target 4.6 (Numerasi)",
        "level": "sma_smk_umum",
        "cost": "gratis_penuh",
        "deadline_year": 2026,
        "url": "https://www.khanacademy.org",
        "description": (
            "Organisasi nirlaba pendidikan global yang menyediakan materi belajar "
            "100% gratis untuk matematika, sains, ekonomi, dan dasar ilmu komputer "
            "bagi siswa, guru, dan pembelajar mandiri."
        ),
    },
    {
        "title": "Coursera Financial Aid & Audit Courses",
        "provider": "Coursera Inc.",
        "category": "beasiswa_dan_pelatihan",
        "target_sdg4": "Target 4.3 (Akses Pendidikan Tinggi Terbuka) & Target 4.4",
        "level": "umum_vokasi",
        "cost": "gratis_bersyarat",
        "deadline_year": 2026,
        "url": "https://www.coursera.org",
        "description": (
            "Akses ribuan kursus universitas dan perusahaan global secara gratis "
            "melalui mode audit atau pengajuan Financial Aid untuk mendapatkan "
            "sertifikat terverifikasi tanpa biaya bagi peserta yang memenuhi syarat."
        ),
    },
    {
        "title": "Google Skillshop (Pelatihan Pemasaran Digital & AI)",
        "provider": "Google",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Digital, Bisnis & Pemasaran)",
        "level": "umum_vokasi",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://skillshop.withgoogle.com",
        "description": (
            "Pusat pelatihan resmi gratis dari Google untuk menguasai keterampilan "
            "pemasaran digital, Google Analytics, Google Ads, serta pemanfaatan "
            "alat AI untuk produktivitas kerja dan UMKM."
        ),
    },
    {
        "title": "Dicoding Indonesia (Kelas Dasar Pemrograman Gratis)",
        "provider": "PT Presentologics (Dicoding Indonesia)",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Pemrograman & Kompetensi Developer)",
        "level": "sma_smk_d1_d2_d3_d4_s1_umum",
        "cost": "pelatihan_gratis",
        "deadline_year": 2026,
        "url": "https://www.dicoding.com",
        "description": (
            "Akademi developer Indonesia yang menyediakan berbagai kelas dasar gratis "
            "berbahasa Indonesia untuk Python, JavaScript, Web, Cloud, AI, dan Git "
            "lengkap dengan ulasan kode dan sertifikat kompetensi."
        ),
    },
    {
        "title": "Codecademy (Kursus Pemrograman Dasar Gratis)",
        "provider": "Codecademy (Skillsoft)",
        "category": "pelatihan",
        "target_sdg4": "Target 4.4 (Keterampilan Coding & Literasi Teknologi)",
        "level": "umum_vokasi",
        "cost": "gratis_bersyarat",
        "deadline_year": 2026,
        "url": "https://www.codecademy.com",
        "description": (
            "Platform pembelajaran coding interaktif langsung di browser yang "
            "menyediakan kursus dasar gratis untuk HTML, CSS, JavaScript, Python, "
            "Java, SQL, dan dasar rekayasa perangkat lunak."
        ),
    },
]


def get_seed_programs() -> list[dict]:
    """Mengembalikan salinan daftar program beasiswa & pelatihan seed."""
    return list(SEED_PROGRAMS)
