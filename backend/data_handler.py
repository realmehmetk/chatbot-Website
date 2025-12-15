import os
import json 

def load_data(file_path: str = "sorular.json") -> str:
    if not os.path.exists(file_path):
        file_path = os.path.join("..", file_path)
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} bulunamadı.")
    
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        text_content = ""

        if isinstance(data, list):
            for item in data:
                text_content += f"Soru: {item.get('question', '')}\n"
                text_content += f"Cevap: {item.get('answer', '')}\n"
                text_content += "---\n"
        elif isinstance(data, dict):
            text_content = json.dumps(data, ensure_ascii=False, indent=2)
        
        print(f"Başarılı: {file_path} yüklendi ve metne çevrildi.")
        return text_content

    except Exception as e:
        print(f"HATA: Veri okunurken bir sorun oluştu: {e}")
        return ""

if __name__ == "__main__":
    print(load_data("sorular.json"))