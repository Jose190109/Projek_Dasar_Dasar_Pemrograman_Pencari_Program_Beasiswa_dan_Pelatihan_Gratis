~ Pencari Program Beasiswa & Pelatihan Gratis (SDG 4) ~

~ Tentang Program
Program "Pencari Program Beasiswa & Pelatihan Gratis (SDG 4)" adalah aplikasi berbasis terminal (*Command Line Interface* / CLI) yang saya susun untuk membantu pelajar, mahasiswa, pendidik, maupun masyarakat umum menemukan informasi program beasiswa dan pelatihan gratis yang mendukung tujuan "Sustainable Development Goal 4 (SDG 4 — Pendidikan Berkualitas)".

Dalam membangun program ini, saya merancangnya agar tetap sederhana dan mudah dipahami karena hanya menggunakan konsep dasar pemrograman Python, yaitu:
- Tipe data dasar: string (`str`), bilangan bulat (`int`), dan boolean (`bool`).
- Struktur data: `list`, `dict`, `set`, dan `tuple`.
- Percabangan: `if`, `elif`, dan `else`.
- Perulangan: `for` dan `while`.
- Fungsi dan modularisasi: kode dipecah ke dalam 5 file Python sesuai bagian tugasnya masing-masing.

Seluruh data program awal (79 program beasiswa dan pelatihan) tersimpan pada `SEED_PROGRAMS` di dalam file `Okta_data_dan_konfigurasi.py` dan dimuat ke memori menggunakan struktur data `list` serta `dict`. Ketika saya menambah, mengedit, atau menghapus data di Mode Pengelola, perubahan tersebut langsung tersimpan dan otomatis memperbarui isi file `Okta_data_dan_konfigurasi.py` tanpa membuat file database atau log eksternal tambahan (kecuali file `.csv` jika saya memilih menu ekspor).

~ Fitur Utama
1. Lihat Semua Program (Menu `[1]`): Menampilkan seluruh program yang tersedia dengan pilihan urutan berdasarkan tahun batas, judul A-Z, penyelenggara, atau ID. Menu ini dapat dipilih berulang kali.
2. Cari & Filter Program (Menu `[2]`): Mencari program berdasarkan kata kunci, kategori, jenjang, skema biaya, serta tahun batas. Menu ini dapat dipilih berulang kali.
3. Lihat Detail Program (Menu `[3]`): Menampilkan informasi lengkap satu program berdasarkan nomor ID. Menu ini dapat dipilih berulang kali.
4. Ekspor Hasil ke CSV (Menu `[4]`): Menyimpan hasil tampilan atau pencarian terakhir ke dalam file berformat `.csv` di folder `exports`. Menu ini dapat dipilih berulang kali.
5. Mode Pengelola (Menu `[5]`): Fitur khusus admin yang dilindungi oleh PIN awal untuk menambah, mengedit, dan menghapus data program (yang otomatis memperbarui file `Okta_data_dan_konfigurasi.py`), melihat statistik, mengganti PIN, serta memulihkan PIN melalui fitur Lupa PIN.
6. Normalisasi & Validasi Input:
   - Input huruf kapital maupun huruf campuran pada pilihan menu, filter, kategori, jenjang, biaya, konfirmasi, nama file CSV, serta skema/domain URL otomatis diubah menjadi huruf kecil atau disesuaikan dengan format sistem.
   - Setiap input yang salah saat memilih menu maupun menjalankan fitur akan langsung menampilkan peringatan bertanda silang `[✗]` beserta keterangannya.

~ Cara Penggunaan dan Menjalankan Program
1. Persiapan
Saya memastikan 'Python 3' sudah terpasang di komputer yang saya gunakan.

2. Menjalankan Program
 - 1. Saya membuka terminal (Command Prompt / PowerShell / Terminal VS Code).
 - 2. Saya masuk ke direktori proyek tempat kelima file Python berada:
   ```bash
   cd "e:\My Drive\Tugas Kuliah\DASPRO\Tugas_Akhir_Daspro\Kelompok_3_Daspro"
   ```
 - 3. Saya menjalankan file utama menggunakan perintah:
   ```bash
   python Jose_menu_dan_utama.py
   ```

3. Alur Penggunaan Menu
Setelah program berjalan, saya akan melihat judul sederhana dan ringkasan jumlah program di database, lalu muncul "MENU UTAMA":
- Memilih Menu `[1]`: Saya memilih urutan tampilan (`1`–`4` atau tekan `Enter` untuk tahun batas). Menu `[1]` dapat dipilih berulang kali sesuai kebutuhan.
- Memilih Menu `[2]`: Saya dapat mengisi satu atau beberapa filter pencarian (atau mengosongkannya untuk melewati filter). Hasil pencarian akan tersimpan untuk keperluan ekspor CSV.
- Memilih Menu `[3]`: Saya memasukkan angka ID program (misalnya `1` atau `15`) untuk melihat deskripsi dan detail lengkap program tersebut.
- Memilih Menu `[4]`: Setelah memiliki hasil dari menu `[1]` atau `[2]`, saya memasukkan nama file (misalnya `program_sdg4.csv`) dan program akan menyimpannya sebagai file `.csv` di folder `exports`.
- Memilih Menu `[5]` (Mode Pengelola):
  - Saya memasukkan PIN pengelola (PIN awal: `######`).
  - Jika berhasil masuk, saya dapat memilih sub-menu tambah program (`1`), edit program (`2`), hapus program (`3`), lihat ringkas (`4`), statistik (`5`), ganti PIN (`6`), atau kembali (`0`). Setiap kali saya menambah, mengedit, atau menghapus data, file `Okta_data_dan_konfigurasi.py` otomatis terupdate.
  - Jika salah memasukkan PIN, program menampilkan `[✗]` beserta opsi `[1] Coba masukkan PIN lagi`, `[2] Lupa PIN`, dan `[0] Kembali ke menu utama`.
  - Jika saya memilih `[2] Lupa PIN`, saya harus menjawab 3 pertanyaan verifikasi (`Nama`, `NIM`, dan `Tanggal Lahir`) secara persis termasuk huruf kapitalnya. Jika ada satu saja kesalahan (termasuk salah huruf kapital), sistem menampilkan `[✗] Jawaban Anda salah.` dan langsung mengembalikan saya ke menu utama. Jika ketiganya benar, saya dapat langsung membuat PIN baru minimal 6 digit angka.
- Memilih Menu `[0]`: Untuk keluar dari program dengan aman.


~ Penjelasan Kode Berdasarkan Setiap File

Berikut kami jabarkan isi dan fungsi kode pada masing-masing dari 5 file program sesuai pembagiannya.
1. `Okta_data_dan_konfigurasi.py`

Nama: Okta Angriani Putri Simbolon  
NIM: 261712029  

Pada file ini, saya menyusun seluruh pengaturan dasar, konstanta validasi, data pemulihan PIN, dan kumpulan data program beasiswa serta pelatihan awal:
- Path & Pengaturan Tampilan: Saya mendefinisikan `BASE_DIR` untuk lokasi folder program, `EXPORT_DIR` untuk folder tujuan ekspor CSV (`exports`), `DATA_FILE` untuk alamat file `data_dan_konfigurasi.py` yang diperbarui saat CRUD, dan `LEBAR = 78` untuk lebar garis pemisah tampilan terminal.
- Autentikasi & Pemulihan PIN: Saya menetapkan `PIN_AWAL = "190109"` sebagai PIN bawaan pengelola dan dictionary `DATA_PEMULIHAN_PIN` berisi kunci `"nama"`, `"nim"`, dan `"tanggal_lahir"` untuk verifikasi fitur Lupa PIN.
- Daftar Pilihan & Label: Saya menggunakan struktur data `set` (`KATEGORI_INPUT`, `JENJANG_INPUT`, `BIAYA_INPUT`) untuk daftar nilai valid, serta `dict` (`LABEL_KATEGORI`, `LABEL_BIAYA`) untuk mengubah kode berformat huruf kecil dan garis bawah menjadi teks yang rapi saat ditampilkan.
- Data Program (`SEED_PROGRAMS`) dan `get_seed_programs()`: Saya menyimpan 79 program beasiswa dan pelatihan gratis dalam bentuk `list` berisi `dict`, masing-masing memiliki field pada `KOLOM` (`title`, `provider`, `category`, `target_sdg4`, `level`, `cost`, `deadline_year`, `url`, `description`). Fungsi `get_seed_programs()` saya buat menggunakan perulangan `for` untuk mengembalikan salinan data sehingga data asli tetap terjaga.

2. `Luviana_keamanan_dan_validasi.py`

Nama: Luviana Br. Tarigan  
NIM: 261712035  

Pada file ini, saya membuat fungsi-fungsi validasi dan normalisasi input agar data yang dimasukkan pengguna sesuai dengan aturan sistem sebelum diproses:
- `bersihkan_teks()`: Saya menggunakan pengecekan tipe data `str`, metode `.strip()`, serta perulangan `for` dan `while` untuk membuang karakter kontrol/spasi ganda dan membatasi panjang teks sesuai `maks_panjang`.
- `validasi_pilihan()`: Saya mengonversi input menjadi huruf kecil (`.lower()`) lalu mengubah spasi dan tanda hubung menjadi garis bawah `_` agar input huruf kapital atau campuran tetap diterima jika cocok dengan `daftar_valid`. Jika tidak cocok, fungsi mengembalikan `(False, pesan_error)`.
- `validasi_tahun()`: Saya memeriksa apakah input tahun berupa angka bulat menggunakan `.isdigit()` dan memastikan nilainya berada pada rentang `2024` hingga `2035`.
- `normalisasi_url()`: Saya memastikan URL diawali `http://` atau `https://` secara *case-insensitive*, lalu mengubah bagian skema dan domain menjadi huruf kecil menggunakan `.split("/", 3)` dan `.lower()`.
- `nama_file_csv_aman()`: Saya membersihkan nama file dengan perulangan `for` sehingga hanya karakter aman yang diperbolehkan, mengubahnya menjadi huruf kecil, memaksa ekstensi file menjadi `.csv`, dan mengarahkan penyimpanannya ke folder `exports`.

3. `Adepia_basis_data_dan_ekspor.py`

Nama: Adepia Br. Naibaho  
NIM: 261712043  

Pada file ini, saya mengelola penyimpanan data di memori (tanpa SQLite/OOP) beserta seluruh operasi CRUD, pencarian, autentikasi PIN, dan ekspor CSV:
- `buat_database()`: Saya menginisialisasi sebuah `dict` utama yang menyimpan `"programs"` (daftar 79 program lengkap dengan nomor `"id"` berurutan), `"next_id"`, `"pin_admin"` (`PIN_AWAL`), dan penghitung `"gagal_pin"`.
- `ambil_statistik()`: Saya menggunakan perulangan `for` untuk menghitung total program, jumlah kategori beasiswa, pelatihan, skema gratis, serta jumlah program per tahun secara terurut.
- `cek_pin_admin()`, `cek_data_pemulihan()`, dan `ubah_pin_admin()`: Saya memeriksa kecocokan PIN pengelola, memverifikasi data `Lupa PIN` secara persis termasuk huruf kapitalnya (`==`), serta memperbarui PIN baru dengan syarat minimal 6 digit angka.
- `ambil_program_by_id()` dan `cari_program()`: Saya menggunakan perulangan `for` untuk mencari program berdasarkan ID maupun filter multikriteria (`keyword`, `category`, `level`, `cost`, `year`), lalu mengurutkannya sesuai pilihan (`deadline_year`, `title`, `provider`, atau `id`).
- `_validasi_data_program()`, `simpan_data_ke_file()`, `tambah_program()`, `edit_program()`, dan `hapus_program()`: Saya memvalidasi setiap field memakai fungsi dari `keamanan_dan_validasi.py`, mencegah judul ganda, serta menambah, memperbarui, atau menghapus item dari `list` program. Setiap perubahan dari ketiga aksi tersebut langsung memanggil `simpan_data_ke_file()` untuk memperbarui `SEED_PROGRAMS` di `data_dan_konfigurasi.py` secara otomatis.
- `ekspor_csv()`: Saya menggunakan modul `csv` (`csv.DictWriter`) untuk menuliskan daftar program hasil tampilan/pencarian ke dalam file `.csv` saja.

4. `Rasyid_tampilan_terminal.py`

Nama: M. Rasyid Ridha  
NIM: 261712033  

Pada file ini, saya mengatur seluruh tampilan antarmuka teks di terminal agar sederhana, rapi, dan konsisten:
- `garis()` dan `section()`: Saya membuat garis pemisah `-` dan judul bagian untuk memisahkan setiap menu atau sub-menu di terminal.
- `info()`, `peringatan()`, dan `error()`: Saya membuat fungsi pesan berawalan `[✓]` untuk keberhasilan, `[!]` untuk informasi, dan tanda silang `[✗]` untuk setiap kesalahan input atau validasi.
- `tanya()`: Saya membaca masukan pengguna dengan `.strip()`, dan jika parameter `lower=True` diaktifkan, input langsung diubah ke huruf kecil secara otomatis.
- `label_kategori()` dan `label_biaya()`: Saya memetakan nilai kode internal ke label yang mudah dibaca menggunakan `dict` `LABEL_KATEGORI` dan `LABEL_BIAYA`.
- `cetak_header_utama()`: Saya menampilkan judul program polos tanpa hiasan atau ASCII art yang rumit.
- `cetak_program()`, `cetak_statistik()`, dan `cetak_detail()`: Saya menggunakan perulangan `for` untuk mencetak daftar program (mode lengkap maupun ringkas), ringkasan statistik per tahun, dan detail lengkap satu program berdasarkan ID.

5. `Jose_menu_dan_utama.py`

Nama: Jose Amando Tarigan  
NIM: 261712041  

Pada file ini, saya mengatur alur utama aplikasi CLI, seluruh logika menu pengguna, mode pengelola, serta penanganan kesalahan input:
- Pengaturan Awal (`sys.dont_write_bytecode = True`): Saya menonaktifkan pembuatan file bytecode agar folder proyek tidak menghasilkan folder `__pycache__` saat dijalankan.
- Fungsi Pembantu (`_validasi_filter_parsial()`): Saya memvalidasi filter pencarian secara parsial agar cocok dengan nilai yang tersedia.
- Menu Pengguna (`menu_lihat()`, `menu_cari()`, `menu_detail()`, `menu_ekspor()`): Saya mengimplementasikan keempat menu utama dengan pengecekan percabangan `if/elif/else` untuk setiap input yang salah agar langsung menampilkan `[✗]` beserta keterangannya, serta meneruskan `lower=True` pada input sistem.
- Mode Pengelola (`admin_tambah()`, `admin_edit()`, `admin_hapus()`, `_lupa_pin()`, `admin_menu()`): Saya mengatur autentikasi PIN awal `190109`, menyediakan pilihan `Lupa PIN` saat salah memasukkan PIN, memverifikasi jawaban `Nama`, `NIM`, dan `Tanggal Lahir` secara persis huruf kapitalnya (jika salah langsung menampilkan `[✗] Jawaban Anda salah.` dan kembali ke menu utama), serta menjalankan seluruh sub-menu pengelola dalam perulangan `while`.
- Titik Masuk Utama (`run_cli()`): Saya menggunakan `while True` untuk menampilkan `MENU UTAMA`, membolehkan seluruh menu `[1]` hingga `[5]` dipilih berapa kali pun sesuai kebutuhan, serta menutup program dengan rapi saat pengguna memilih `[0]` atau menekan `Ctrl+C`.
