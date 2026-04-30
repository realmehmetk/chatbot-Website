import json
import os

class DataHandler:
    def __init__(self, filename: str = "sorular.json"):
        self.filename = filename
        self.json_path: str | None = self._find_file(filename)
        self.data = self.load_data()

    def _find_file(self, filename: str) -> str | None:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        base_dir = os.path.dirname(current_dir)

        paths_to_check = [
            os.path.join(base_dir, "data", filename), 
            os.path.join(current_dir, filename),       
            os.path.join(base_dir, filename),          
            filename                                   
        ]

        for path in paths_to_check:
            if os.path.exists(path):
                return path
        
        return None

    def load_data(self):
        if not self.json_path:
            print(f"⚠️ UYARI: '{self.filename}' bulunamadı. JSON cevapları çalışmayacak.")
            return []
        
        json_path = self.json_path
        assert json_path is not None
        try:
            with open(json_path, "r", encoding="utf-8") as f:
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
    print(f"Yüklenen Soru Sayısı: {len(handler.data)}")