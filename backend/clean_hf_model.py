import os
import gc
from pathlib import Path
import torch
from huggingface_hub import snapshot_download

try:
    from safetensors.torch import load_file as st_load, save_file as st_save
except ImportError:
    st_load = st_save = None

MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
OUT_DIR = Path(__file__).parent.parent / "models" / "paraphrase-multilingual-MiniLM-L12-v2-clean"

def remove_position_ids_from_state_dict(state_dict: dict) -> int:
    keys = [k for k in state_dict.keys() if k.endswith("embeddings.position_ids")]
    for k in keys:
        del state_dict[k]
    return len(keys)

def main():
    print(f"Hedef klasör: {OUT_DIR}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Model indiriliyor (snapshot)...")
    local_path = snapshot_download(
        repo_id=MODEL_ID,
        local_dir=str(OUT_DIR),
        local_dir_use_symlinks=False,
        ignore_patterns=["*.msgpack", "*.h5", "*.ot"] 
    )
    print("İndirildi:", local_path)

    candidates = list(OUT_DIR.rglob("pytorch_model.bin")) + list(OUT_DIR.rglob("model.safetensors"))

    if not candidates:
        print("❌ Model ağırlık dosyası bulunamadı!")
        return

    cleaned_any = False

    for weight_path in candidates:
        print("\nKontrol ediliyor:", weight_path.name)

        if weight_path.name.endswith(".bin"):
            sd = torch.load(weight_path, map_location="cpu", weights_only=True)
            removed = remove_position_ids_from_state_dict(sd)
            if removed > 0:
                torch.save(sd, weight_path)
                print(f"✅ Temizlendi: {removed} anahtar silindi (.bin)")
                cleaned_any = True
            else:
                print("Temizlenecek bir şey yok (.bin)")

        elif weight_path.name.endswith(".safetensors"):
            if st_load is None:
                print("⚠️ safetensors kütüphanesi eksik, bu dosya atlanıyor.")
                continue

            mapped_sd = st_load(str(weight_path))
            sd = {k: v.clone() for k, v in mapped_sd.items()}

            del mapped_sd
            gc.collect() 

            removed = remove_position_ids_from_state_dict(sd)
            if removed > 0:
                temp_path = str(weight_path) + ".tmp"
                st_save(sd, temp_path)
                os.remove(str(weight_path)) 
                os.rename(temp_path, str(weight_path)) 
                
                print(f"✅ Temizlendi: {removed} anahtar silindi (.safetensors)")
                cleaned_any = True
            else:
                print("Temizlenecek bir şey yok (.safetensors)")

    if cleaned_any:
        print("\n🎉 İşlem tamam! Model 'models' klasöründe hazır.")
    else:
        print("\n👍 Model zaten temiz veya işlem gerekmedi.")

if __name__ == "__main__":
    main()