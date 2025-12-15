import os 
from itertools import cycle
from dotenv import load_dotenv

load_dotenv()

def _create_key_cycle(env_var_name):
    keys_str = os.getenv(env_var_name, "")
    keys_list = [k.strip() for k in keys_str.split(",") if k.strip()]

    if not keys_list:
        return None
    
    return cycle(keys_list)

_gemini_key_cycle = _create_key_cycle("Gemini_API_Key")
_openai_key_cycle = _create_key_cycle("OpenAI_API_Key")

_gemini_cycle = cycle(_gemini_key_cycle) if _gemini_key_cycle else None
_openai_cycle = cycle(_openai_key_cycle) if _openai_key_cycle else None

def get_next_gemini_key():
    if _gemini_key_cycle is None:
        raise ValueError("Gemini_API_Key environment variable is not set or empty.")
    return next(_gemini_key_cycle)

def get_next_openai_key():
    if _openai_key_cycle is None:
        raise ValueError("OpenAI_API_Key environment variable is not set or empty.")
    return next(_openai_key_cycle)

def get_gemini_count():
    return len(_gemini_key_cycle)

def get_openai_count():
    return len(_openai_key_cycle)