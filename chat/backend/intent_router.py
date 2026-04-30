import os
from dataclasses import dataclass
from typing import Dict, List, Optional

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

INTENT_EXAMPLES = {
    "greeting": [
        "merhaba", "selam", "selamlar", "günaydın", "iyi akşamlar",
        "hi", "hello", "hey", "selamün aleyküm", "sa", "naber", "ne haber", "aga", "kanka"
    ],
    "thanks": [
        "teşekkürler", "teşekkür ederim", "sağ ol", "eyvallah",
        "çok sağol", "eline sağlık", "adamsın", "thanks", "teşekkür"
    ],
    "goodbye": [
        "görüşürüz", "bay bay", "bye", "hoşçakal", "iyi geceler",
        "kendine iyi bak", "kaçtım ben", "hadi görüşürüz", "güle güle", "hadi bb"
    ],
    "complaint": [
        "çalışmıyor", "hata veriyor", "bozuldu", "yanlış cevap",
        "bu ne biçim cevap", "saçmalama", "anlamadım", "yapamıyorum"
    ]
}

@dataclass
class IntentResult:
    intent: str       # 'greeting', 'thanks', 'unknown' vb.
    score: float      # Benzerlik skoru (Düşük = Daha benzer)
    confidence: float # Güven oranı (0.0 - 1.0 arası)

class IntentRouter:
    def __init__(self, examples_by_intent: Optional[Dict[str, List[str]]] = None):
        if examples_by_intent is None:
            examples_by_intent = INTENT_EXAMPLES

        print("🧠 Niyet Algılayıcı (Intent Router) hazırlanıyor...")
        
        # --- 1. YEREL MODEL YOLU ---
        # backend klasörünün bir üstüne çık -> models -> model adı
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.model_path = os.path.join(base_dir, "models", "paraphrase-multilingual-MiniLM-L12-v2-clean")
        
        if not os.path.exists(self.model_path):
            print(f"❌ KRİTİK HATA: Model klasörü bulunamadı!\nBeklenen Yol: {self.model_path}")
            print("Lütfen 'clean_hf_model.py' scriptini çalıştırıp modeli indirin.")
            # Hata fırlat ki çalıştığını sanma
            raise FileNotFoundError(f"Model bulunamadı: {self.model_path}")

        print(f"📂 Yerel Model Yükleniyor: models/{os.path.basename(self.model_path)}")
        
        # Model localden yükleniyor
        self.embeddings = HuggingFaceEmbeddings(
            model_name=self.model_path,
            encode_kwargs={"normalize_embeddings": True} 
        )

        # --- 2. VEKTÖR VERİTABANI OLUŞTUR ---
        docs = []
        for intent, examples in examples_by_intent.items():
            for ex in examples:
                if ex and ex.strip():
                    docs.append(Document(page_content=ex, metadata={"intent": intent}))

        self.vector_store = FAISS.from_documents(docs, self.embeddings)
        print("✅ Niyet Algılayıcı Hazır ve Hafızaya Yüklendi!")

    def classify(self, text: str, threshold: float = 0.45) -> IntentResult:
        """
        Gelen metnin niyetini anlar.
        threshold: Benzerlik eşiği (0.45'in altı benzer demektir)
        """
        clean_text = text.strip().lower()
        if not clean_text:
             return IntentResult(intent="unknown", score=1.0, confidence=0.0)

        word_count = len(clean_text.split())
        if word_count > 5:
            return IntentResult(intent="unknown", score=1.0, confidence=0.0)

        # Vektör Araması Yap (En benzer 1 taneyi getir)
        results = self.vector_store.similarity_search_with_score(clean_text, k=1)
        
        if not results:
            return IntentResult(intent="unknown", score=1.0, confidence=0.0)

        doc, score = results[0]
        intent = doc.metadata["intent"]
        
        # FAISS Skoru: 0 = Birebir Aynı, 1+ = Çok Farklı
        # Eğer skor eşikten yüksekse (benzemiyorsa) -> unknown
        if score > threshold:
            return IntentResult(intent="unknown", score=score, confidence=0.0)
        
        # Güven skoru
        confidence = max(0.0, 1.0 - score)
        
        return IntentResult(intent=intent, score=score, confidence=confidence)

# Test Bloğu
if __name__ == "__main__":
    try:
        router = IntentRouter()
        
        test_sentences = [
            "Selam",
            "Merhaba nasılsın",
            "Teşekkürler",
            "Bot çalışmıyor hata veriyor",
            "Ege üniversitesi nerede?",
            "Selam, yapay zeka nedir?"
        ]
        
        print("\n--- TEST SONUÇLARI ---")
        for sent in test_sentences:
            res = router.classify(sent)
            print(f"📝 '{sent}' -> {res.intent.upper()} (Skor: {res.score:.4f})")
            
    except Exception as e:
        print(f"\n💥 HATA: {e}")