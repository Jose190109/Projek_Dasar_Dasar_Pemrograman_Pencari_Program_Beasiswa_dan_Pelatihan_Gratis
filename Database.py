"""
Database.py
-----------
Modul data seed untuk aplikasi Pencari Beasiswa & Pelatihan SDG 4.
Berisi daftar program beasiswa dan pelatihan beserta kolom-kolom yang digunakan.
Diimpor oleh Bagian_Utama_Data.py sebagai sumber data awal (seed data).
"""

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
]


def get_seed_programs() -> list[dict]:
    """Mengembalikan salinan daftar program beasiswa & pelatihan seed."""
    return list(SEED_PROGRAMS)
