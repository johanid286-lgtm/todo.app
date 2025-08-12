# Todo List Web App

## 1. Deskripsi Aplikasi
Aplikasi web Todo List sederhana ini dibuat untuk membantu mengelola daftar tugas sehari-hari secara mudah dan terorganisir. Pengguna dapat menambah, mengedit, menghapus, dan mengelola tugas berdasarkan kategori pribadi dan umum. Aplikasi ini dibangun menggunakan Python dengan framework Flask sebagai backend, SQLite sebagai database ringan untuk penyimpanan data, serta HTML dan CSS untuk tampilan antarmuka web yang responsif dan sederhana.

## 2. Cara Aplikasi Dibangun
Aplikasi ini dikembangkan dengan pendekatan minimalis menggunakan teknologi open-source yang mudah dipelajari dan dioperasikan:

- **Backend**: Python Flask digunakan untuk menangani routing, pengolahan data, dan komunikasi dengan database.
- **Database**: SQLite digunakan sebagai database lokal yang ringan, tanpa perlu konfigurasi server terpisah.
- **Frontend**: HTML dan CSS digunakan untuk membuat tampilan halaman web yang bersih dan mudah digunakan.
- Aplikasi ini menggunakan pola request-response standar Flask dengan template rendering menggunakan Jinja2.

## 3. Fitur-fitur Utama
- Tambah, edit, hapus tugas
- Kategori tugas: Pribadi dan Umum
- Reset seluruh daftar tugas
- Tampilan web responsif dengan CSS sederhana

## 4. Teknologi yang Digunakan
- Python 3.x
- Flask (web framework)
- SQLite (database ringan)
- HTML & CSS

## 5. Struktur Folder dan Penjelasan Isi File

- **`app.py`**  
  File utama aplikasi yang berisi kode backend menggunakan Flask.  
  Meliputi routing untuk halaman web, koneksi ke database SQLite, dan logika fitur seperti tambah, edit, hapus, reset tugas.

- **`templates/`**  
  Folder yang berisi file-file HTML template untuk halaman web.  
  Menggunakan Jinja2 templating untuk menyisipkan data dinamis ke dalam halaman seperti daftar tugas dan form.

- **`static/`**  
  Folder yang berisi file statis seperti file CSS untuk styling agar tampilan web menjadi menarik dan responsif.

- **`database.db`**  
  File database SQLite yang menyimpan data tugas-tugas dan kategori secara lokal.

- **`requirements.txt`**  
  Berisi daftar package Python yang diperlukan oleh aplikasi, agar bisa di-install menggunakan `pip`.

## 6. Cara Instalasi dan Menjalankan Aplikasi
1. Clone repository ini:
    ```bash
    git clone <URL_REPOSITORY>
    cd nama_folder_project
    ```

2. Buat virtual environment dan aktifkan:
    ```bash
    python3 -m venv venv
    source venv/bin/activate   # Linux/macOS
    venv\Scripts\activate      # Windows
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4. Jalankan aplikasi:
    ```bash
    python app.py
    ```

5. Buka browser dan akses:
    ```
    http://127.0.0.1:5000
    ```

## 7. Rencana Pengembangan Kedepan
- Menambah fitur pencarian tugas dan filter berdasarkan tanggal
- Implementasi API untuk mobile app
- Menambah UI/UX yang lebih interaktif dan menarik

## 8. Cara Terhubung ke Aplikasi Web
Pastikan `app.py` dijalankan dan buka alamat yang diberikan (biasanya http://127.0.0.1:5000) di browser kamu untuk mengakses aplikasi web todo list ini.

## 9. Tujuan Aplikasi

Aplikasi Todo List ini dibuat dengan tujuan:

- Membantu pengguna mengelola dan mengorganisir tugas sehari-hari secara mudah dan efisien.
- Menyediakan aplikasi yang ringan dan mudah dijalankan tanpa perlu konfigurasi rumit.
- Menjadi dasar pembelajaran untuk membangun aplikasi web sederhana dengan Python Flask dan SQLite.
- Memberikan platform yang dapat dikembangkan lebih lanjut, seperti menambahkan fitur kolaborasi, pengingat, dan integrasi dengan perangkat lain.
- Meningkatkan produktivitas pengguna dengan pengelolaan tugas yang terstruktur berdasarkan kategori dan tanggal pengerjaan.
