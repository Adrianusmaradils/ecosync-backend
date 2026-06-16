from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Nasabah(Base):
    __tablename__ = "nasabah"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String, index=True)
    # ID Unik otomatis, contoh: NSB-2026-0001
    nomor_registrasi = Column(String, unique=True, index=True)
    saldo_poin = Column(Integer, default=0)
    total_berat_sampah = Column(Float, default=0.0)