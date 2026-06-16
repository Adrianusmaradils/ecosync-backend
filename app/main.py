from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.ai_agent import TrashClassifierAgent
from app.database import engine, Base, get_db
import app.models as models
import random

# 1. Perintah otomatis untuk membuat tabel di PostgreSQL saat aplikasi start
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EcoSync API",
    description="Sistem Backend Terintegrasi untuk Manajemen Bank Sampah Pintar",
    version="1.0.0"
)

ai_agent = TrashClassifierAgent()

@app.get("/")
def read_root():
    return {"status": "active", "message": "EcoSync API is running smoothly!"}

@app.post("/api/v1/trash/classify")
def classify_trash(description: str):
    result = ai_agent.predict_category(description)
    return result

# 2. Endpoint Baru: Registrasi Nasabah Baru dengan ID Otomatis (Format: NSB-2026-XXXX)
@app.post("/api/v1/nasabah/register")
def register_nasabah(nama: str, db: Session = Depends(get_db)):
    """
    Mendaftarkan nasabah baru ke database dengan nomor registrasi unik otomatis.
    """
    # Logika pembuatan nomor registrasi unik
    tahun_sekarang = "2026"
    angka_acak = random.randint(1000, 9999)
    no_reg = f"NSB-{tahun_sekarang}-{angka_acak}"
    
    # Validasi ke database untuk memastikan ID belum pernah terpakai
    db_user = db.query(models.Nasabah).filter(models.Nasabah.nomor_registrasi == no_reg).first()
    if db_user:
        raise HTTPException(status_code=400, detail="ID sudah terpakai, silakan coba lagi.")
    
    # Simpan data nasabah baru ke PostgreSQL
    nasabah_baru = models.Nasabah(nama=nama, nomor_registrasi=no_reg)
    db.add(nasabah_baru)
    db.commit()
    db.refresh(nasabah_baru)
    
    return {
        "message": "Nasabah berhasil terdaftar!",
        "data": {
            "id_database": nasabah_baru.id,
            "nama": nasabah_baru.nama,
            "nomor_registrasi": nasabah_baru.nomor_registrasi,
            "saldo_poin": nasabah_baru.saldo_poin
        }
    }