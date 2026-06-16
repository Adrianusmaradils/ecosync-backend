from pydantic import BaseModel

class TransaksiCreate(BaseModel):
    nomor_registrasi: str  # ID Nasabah, contoh: NSB-2026-1234
    deskripsi_sampah: str  # Contoh: "botol plastik bekas coca cola"
    berat: float           # Contoh: 2.5 (dalam kg)