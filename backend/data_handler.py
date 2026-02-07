import json
import os

class DataHandler:
    def __init__(self, file_path="sorular.json"):
        self.json_path = self._find_file(file_path)
        self.data = self.load_data()

    def _find_file(self, filename):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        path1 = os.path.join(current_dir, filename)

        path2 = os.path.join(os.path.dirname(current_dir), filename)

        path3 = filename

        if os.path.exists(path1): return path1
        if os.path.exists(path2): return path2
        if os.path.exists(path3): return path3
        
        return None

    def load_data(self):
        if not self.json_path:
            print(f"⚠️ Veri dosyası (sorular.json) hiçbir yerde bulunamadı.")
            return []
        
        try:
            with open(self.json_path, "r", encoding="utf-8") as f:
                content = json.load(f)
                if isinstance(content, dict) and "questions" in content:
                    return content["questions"]
                elif isinstance(content, list):
                    return content
                return []
        except Exception as e:
            print(f"❌ JSON okuma hatası: {e}")
            return []

    def find_answer(self, user_input):
        if not self.data:
            return None
            
        user_input = user_input.lower().strip()
        
        for item in self.data:
            soru = item.get("question") or item.get("soru")
            cevap = item.get("answer") or item.get("cevap")
            
            if soru and soru.lower().strip() == user_input:
                print(f"🎯 Veritabanından hızlı cevap bulundu: {soru}")
                return cevap
            
        return None

if __name__ == "__main__":
    handler = DataHandler()
    print(f"Yüklenen Veri Sayısı: {len(handler.data)}")