import os
from itertools import cycle
from dotenv import load_dotenv

load_dotenv()

def _get_keys_list(env_var_name):
    """Bu fonksiyon sadece temizlenmiş LİSTEYİ döndürür (Cycle değil)"""
    keys_str = os.getenv(env_var_name, "")
    keys_list = [k.strip() for k in keys_str.split(",") if k.strip()]
    return keys_list

# 1. Önce Listeleri Oluşturuyoruz (Sayabilmek için bunları saklamamız lazım)
_gemini_keys_list = _get_keys_list("Gemini_API_Key")
_openai_keys_list = _get_keys_list("OpenAI_API_Key")

# 2. Şimdi Döngüleri (Cycle) Oluşturuyoruz (Sırayla dağıtmak için)
# Eğer liste boşsa None yapıyoruz ki hata vermesin
_gemini_cycle = cycle(_gemini_keys_list) if _gemini_keys_list else None
_openai_cycle = cycle(_openai_keys_list) if _openai_keys_list else None

# --- Fonksiyonlar ---

def get_next_gemini_key():
    if _gemini_cycle is None:
        raise ValueError("Gemini_API_Key environment variable is not set or empty.")
    return next(_gemini_cycle) # Döngüden sıradakini ver

def get_next_openai_key():
    if _openai_cycle is None:
        raise ValueError("OpenAI_API_Key environment variable is not set or empty.")
    return next(_openai_cycle) # Döngüden sıradakini ver

def get_gemini_count():
    # DÜZELTME BURADA: Döngünün değil, LİSTENİN uzunluğunu ölçüyoruz
    return len(_gemini_keys_list)

def get_openai_count():
    return len(_openai_keys_list)