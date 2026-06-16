from fastapi import HTTPException

class TrashClassifierAgent:
    """Agen pintar untuk membantu petugas mengategorikan jenis sampah baru"""
    
    def __init__(self):
        # Di dunia nyata, Anda bisa mengintegrasikan OpenAI, Gemini, atau model lokal
        self.categories = {
            "organik": ["daun", "sisa makanan", "sayur", "buah", "ranting"],
            "anorganik": ["plastik", "botol", "kaleng", "kardus", "kertas"],
            "b3": ["baterai", "lampu", "oli", "elektronik rusak"]
        }

    def predict_category(self, description: str) -> dict:
        desc_lower = description.lower()
        
        # Logika pencarian berbasis teks (bisa ditingkatkan ke LLM/AI Agent nyata)
        for category, keywords in self.categories.items():
            if any(keyword in desc_lower for keyword in keywords):
                # Tentukan estimasi poin per kg secara otomatis
                points = 1000 if category == "organik" else (2500 if category == "anorganik" else 500)
                return {"kategori": category, "estimasi_poin_per_kg": points, "status": "verified"}
                
        raise HTTPException(status_code=400, detail="Kategori sampah tidak dikenali oleh AI Agent.")