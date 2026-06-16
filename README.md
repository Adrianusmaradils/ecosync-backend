# 🌍 EcoSync API — Smart Waste Management Backend

EcoSync adalah platform backend modern berbasis **FastAPI** yang dirancang untuk mendigitalisasi operasional Bank Sampah konvensional. Sistem ini mengintegrasikan **AI Agent** untuk otomatisasi klasifikasi jenis sampah dan estimasi poin secara riil, serta menggunakan **PostgreSQL** untuk manajemen data terstruktur.

Aplikasi ini sepenuhnya ter-kontenisasi menggunakan **Docker** sehingga dapat dijalankan secara konsisten di lingkungan kerja mana pun tanpa konfigurasi manual yang rumit.

## 🚀 Fitur Utama

- **Otomatisasi AI Agent:** Mengklasifikasikan deskripsi teks sampah menjadi kategori (*Organik*, *Anorganik*, *B3*) beserta estimasi poin per kilogram secara instan.
- **Generasi ID Otomatis:** Pembuatan nomor registrasi nasabah yang unik berbasis algoritma kode sistem (`NSB-2026-XXXX`).
- **Skema Database Relasional:** Didukung oleh PostgreSQL untuk mencatat performa saldo poin dan berat sampah nasabah secara aman.
- **Dokumentasi API Interaktif:** Langsung terintegrasi dengan Swagger UI (`/docs`).

## 🛠️ Tech Stack

- **Core Framework:** Python 3.10, FastAPI
- **Database & ORM:** PostgreSQL, SQLAlchemy
- **Environment & Deployment:** Docker, Docker Compose

## 📦 Cara Menjalankan Proyek (Local Deployment)

### Prasyarat
Pastikan Anda sudah menginstal **Docker** di komputer Anda.

### Langkah Instalasi
1. Clone repositori ini ke komputer lokal Anda:
   ```bash
   git clone [https://github.com/USERNAME_ANDA/ecosync-backend.git](https://github.com/Adrianusmaradils/ecosync-backend.git)
   cd ecosync-backend