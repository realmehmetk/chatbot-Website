import os
import json
from dotenv import load_dotenv

# PDF ve Metin İşleyiciler
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Yerel Embedding Modeli (Çok dilli — Türkçe destekli)
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

load_dotenv()

class RAGService:
    def __init__(self):
        print("🔧 RAG Servisi Başlatılıyor...")
        
        # Proje kök dizinini bul (backend'in bir üstü)
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        print("📥 Yerel Beyin (Embedding) Yükleniyor...")
        
        # Çok dilli model yolunu belirle (intent_router ve main ile aynı model)
        model_path = os.path.join(self.base_dir, "models", "paraphrase-multilingual-MiniLM-L12-v2-clean")
        
        if os.path.exists(model_path):
            print(f"🧠 Yerel Model Kullanılıyor: models/{os.path.basename(model_path)}")
            self.embeddings = HuggingFaceEmbeddings(model_name=model_path)
        else:
            print("⚠️ Yerel model bulunamadı! HuggingFace üzerinden varsayılan model deneniyor (Yavaş olabilir)...")
            self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
        
        self.vector_db_path = os.path.join(self.base_dir, "faiss_index")
        self.vector_store = self._initialize_vector_store()

    def _initialize_vector_store(self):
        if os.path.exists(self.vector_db_path):
            try:
                return FAISS.load_local(
                    self.vector_db_path, 
                    self.embeddings, 
                    allow_dangerous_deserialization=True
                )
            except Exception as e:
                print(f"⚠️ İndeks yenileniyor: {e}")
                import shutil
                if os.path.exists(self.vector_db_path):
                    shutil.rmtree(self.vector_db_path)
        
        return self._create_vector_store()

    def _create_vector_store(self):
        print("🔄 'data' klasörü taranıyor...")
        docs = []
        
        # Mutlak yol kullan
        data_folder = os.path.join(self.base_dir, "data")
        
        if not os.path.exists(data_folder):
            print(f"❌ HATA: '{data_folder}' klasörü bulunamadı!")
            # Boş dönmemek için dummy data
            docs = [Document(page_content="Veri klasörü yok.")]
        else:
            for file in os.listdir(data_folder):
                file_path = os.path.join(data_folder, file)
                
                # 1. PDF Okuma
                if file.endswith(".pdf"):
                    print(f"📄 PDF Okunuyor: {file}")
                    try:
                        loader = PyPDFLoader(file_path)
                        docs.extend(loader.load())
                    except Exception as e:
                        print(f"⚠️ PDF Hatası ({file}): {e}")

                # 2. JSON Okuma (Senin güncel dosyan burada)
                elif file.endswith(".json"):
                    print(f"📂 JSON Okunuyor: {file}")
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            data = json.load(f)
                            # Yapı kontrolü
                            items = data.get("questions", []) if isinstance(data, dict) else data
                            
                            if isinstance(items, list):
                                for item in items:
                                    soru = item.get("question") or item.get("soru", "")
                                    cevap = item.get("answer") or item.get("cevap", "")
                                    if soru and cevap:
                                        full_text = f"SORU: {soru}\nCEVAP: {cevap}"
                                        docs.append(Document(page_content=full_text, metadata={"source": file}))
                            else:
                                print(f"⚠️ JSON formatı beklenmedik: {file}")
                    except Exception as e:
                        print(f"❌ JSON hatası ({file}): {e}")

        if not docs:
            print("⚠️ Veri bulunamadı, boş veritabanı oluşturuluyor.")
            docs = [Document(page_content="Henüz bilgi yok.")]

        # 3. Veritabanını Kur
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        splits = text_splitter.split_documents(docs)
        
        vector_store = FAISS.from_documents(splits, self.embeddings)
        vector_store.save_local(self.vector_db_path)
        print(f"✅ Veritabanı hazır! {len(docs)} parça bilgi işlendi.")
        return vector_store

    def get_relevant_context(self, query):
        if not self.vector_store:
            return ""
        docs = self.vector_store.similarity_search(query, k=3)
        return "\n\n".join([doc.page_content for doc in docs])