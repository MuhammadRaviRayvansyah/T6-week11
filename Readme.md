T6-Week11: Desktop Post Manager
Aplikasi manajemen postingan berbasis desktop yang dibangun menggunakan Python dan library PySide6. Aplikasi ini terhubung secara real-time ke REST API untuk mengelola data artikel/postingan.

Nama  : Muhammad Ravi Rayvansyah
NIM   : F1D02410078
Kelas : C

Fitur Aplikasi
Fetch Data: Menampilkan daftar post secara otomatis dari REST API.
Multi-Threading: Menggunakan QThread sehingga aplikasi tetap responsif tidak freeze saat berkomunikasi dengan server.
CRUD Operations: Mendukung Tambah, Edit, dan Hapus data.
Detail View: Menampilkan isi konten lengkap beserta komentar terkait saat baris tabel diklik.
Validasi Slug: Memastikan slug unik dan memenuhi syarat sebelum dikirim ke server.
Search Filter: Fitur pencarian berdasarkan judul secara langsung.

Teknologi yang Digunakan
Bahasa: Python
GUI Framework: PySide6
HTTP Client: Requests
Threading: QThread & QSignal

1. Tampilan Utama
![Dashboard](screenshots/1.png)

2. Tambah Data
![Tambah Post](screenshots/2.png)

3. Tampilan Utama
![Post Detail](screenshots/3.png)

4. Tambah Data
![Edit Post](screenshots/4.png)

3. Tampilan Utama
![Hapus Post](screenshots/5.png)

4. Tambah Data
![Notif Post Berhasil Dibuat](screenshots/6.png)