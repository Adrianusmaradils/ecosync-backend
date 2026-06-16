from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.ai_agent import TrashClassifierAgent
from app.database import engine, Base, get_db
import app.models as models
import app.schemas as schemas # Import skema baru
import random

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EcoSync API",
    description="Sistem Backend Terintegrasi untuk Manajemen Bank Sampah Pintar",
    version="1.1.0" # Naikkan versi
)

ai_agent = TrashClassifierAgent()

@app.get("/")
def read_root():
    return {"status": "active", "message": "EcoSync API is running smoothly!"}

@app.post("/api/v1/nasabah/register")
def register_nasabah(nama: str, db: Session = Depends(get_db)):
    tahun_sekarang = "2026"
    angka_acak = random.randint(1000, 9999)
    no_reg = f"NSB-{tahun_sekarang}-{angka_acak}"
    
    db_user = db.query(models.Nasabah).filter(models.Nasabah.nomor_registrasi == no_reg).first()
    if db_user:
        raise HTTPException(status_code=400, detail="ID sudah terpakai, silakan coba lagi.")
    
    nasabah_baru = models.Nasabah(nama=nama, nomor_registrasi=no_reg)
    db.add(nasabah_baru)
    db.commit()
    db.refresh(nasabah_baru)
    return {"message": "Nasabah berhasil terdaftar!", "data": nasabah_baru}

# --- ENDPOINT BARU: TRANSAKSI SETOR SAMPAH TERINTEGRASI AI ---
@app.post("/api/v1/transaksi/setor")
def setor_sampah(payload: schemas.TransaksiCreate, db: Session = Depends(get_db)):
    # 1. Cari nasabah berdasarkan nomor registrasi
    nasabah = db.query(models.Nasabah).filter(
        models.Nasabah.nomor_registrasi == payload.nomor_registrasi
    ).first()
    
    if not nasabah:
        raise HTTPException(status_code=404, detail="Nasabah dengan nomor registrasi tersebut tidak ditemukan.")
    
    # 2. Analisis sampah menggunakan AI Agent
    ai_result = ai_agent.predict_category(payload.deskripsi_sampah)
    kategori = ai_result.get("kategori", "anorganik")
    poin_per_kg = ai_result.get("estimasi_poin_per_kg", 1000)
    
    # 3. Hitung total kalkulasi poin
    total_poin_transaksi = int(payload.berat * poin_per_kg)
    
    # 4. Update data akumulasi pada profil Nasabah
    nasabah.saldo_poin += total_poin_transaksi
    nasabah.total_berat_sampah += payload.berat
    
    # 5. Catat nota transaksi baru ke database
    nota_transaksi = models.Transaksi(
        nasabah_id=nasabah.id,
        deskripsi_sampah=payload.deskripsi_sampah,
        kategori=kategori,
        berat=payload.berat,
        poin_didapat=total_poin_transaksi
    )
    
    db.add(nota_transaksi)
    db.commit()
    db.refresh(nota_transaksi)
    
    return {
        "message": "Transaksi setoran sampah berhasil dicatat!",
        "detail_transaksi": {
            "id_transaksi": nota_transaksi.id,
            "nomor_registrasi_nasabah": nasabah.nomor_registrasi,
            "nama_nasabah": nasabah.nama,
            "sampah": nota_transaksi.deskripsi_sampah,
            "kategori_ai": nota_transaksi.kategori,
            "berat_kg": nota_transaksi.berat,
            "poin_masuk": nota_transaksi.poin_didapat,
            "tanggal": nota_transaksi.tanggal_transaksi
        },
        "saldo_terbaru_nasabah": {
            "total_saldo_poin": nasabah.saldo_poin,
            "total_akumulasi_berat_kg": nasabah.total_berat_sampah
        }
    }

# --- TAMBAHKAN ENDPOINT INI DI BAGIAN PALING BAWAH FILE app/main.py ---

@app.get("/api/v1/transaksi/nasabah/{no_reg}")
def get_riwayat_nasabah(no_reg: str, db: Session = Depends(get_db)):
    """
    Mengambil semua riwayat transaksi setoran sampah milik satu nasabah tertentu.
    """
    # 1. Cari nasabah berdasarkan nomor registrasi
    nasabah = db.query(models.Nasabah).filter(models.Nasabah.nomor_registrasi == no_reg).first()
    if not nasabah:
        raise HTTPException(status_code=404, detail="Nomor registrasi nasabah tidak ditemukan.")
    
    # 2. Ambil semua transaksi yang terhubung dengan id nasabah tersebut
    daftar_transaksi = db.query(models.Transaksi).filter(models.Transaksi.nasabah_id == nasabah.id).all()
    
    return {
        "nomor_registrasi": nasabah.nomor_registrasi,
        "nama_nasabah": nasabah.nama,
        "total_transaksi": len(daftar_transaksi),
        "riwayat": daftar_transaksi
    }


@app.get("/api/v1/transaksi/semua")
def get_semua_transaksi(db: Session = Depends(get_db)):
    """
    Mengambil seluruh riwayat transaksi yang ada di sistem (Fitur Admin).
    """
    semua_transaksi = db.query(models.Transaksi).all()
    return {
        "total_seluruh_transaksi": len(semua_transaksi),
        "data": semua_transaksi
    }