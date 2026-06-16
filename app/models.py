from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
import datetime

class Nasabah(Base):
    __tablename__ = "nasabah"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String, index=True)
    nomor_registrasi = Column(String, unique=True, index=True)
    saldo_poin = Column(Integer, default=0)
    total_berat_sampah = Column(Float, default=0.0)

    # Relasi ke tabel transaksi
    transaksi = relationship("Transaksi", back_populates="nasabah")

# --- TAMBAHKAN MODEL BARU INI ---
class Transaksi(Base):
    __tablename__ = "transaksi"

    id = Column(Integer, primary_key=True, index=True)
    nasabah_id = Column(Integer, ForeignKey("nasabah.id"))
    deskripsi_sampah = Column(String)
    kategori = Column(String) # Organik / Anorganik / B3
    berat = Column(Float) # Dalam satuan Kilogram (kg)
    poin_didapat = Column(Integer)
    tanggal_transaksi = Column(DateTime, default=datetime.datetime.utcnow)

    # Relasi balik ke nasabah
    nasabah = relationship("Nasabah", back_populates="transaksi")