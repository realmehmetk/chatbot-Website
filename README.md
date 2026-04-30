# Ege Yapay Zeka Topluluğu Web Sitesi 🚀

Bu proje, Ege Yapay Zeka Topluluğu'nun resmi web sitesidir. Modern bir frontend, PocketBase tabanlı bir yönetim paneli ve AI destekli bir chatbot sisteminden oluşur.

## 📂 Proje Yapısı

| Klasör | Açıklama | Teknoloji | Port |
| :--- | :--- | :--- | :--- |
| **frontend/** | Kullanıcı arayüzü ve chatbot widget'ı | HTML, CSS, JS | 8001 |
| **backend/** | Veritabanı ve Yönetim Paneli | PocketBase (Docker) | 8090 |
| **chat/** | AI Chatbot Arkayüzü (RAG Destekli) | FastAPI, Python | 8000 |

---

## 🛠️ Kurulum ve Çalıştırma

Sistemin tam fonksiyonel çalışması için üç servisin de aktif olması gerekir.

### 1. Veritabanı (PocketBase)
Docker kullanarak PocketBase servisini başlatın:
```powershell
cd backend
docker build -t egeai-backend .
docker run -d -p 8090:8090 -v "${PWD}/pb_data:/pb/pb_data" egeai-backend
```
*Yönetim paneline `http://localhost:8090/_/` adresinden ulaşabilirsiniz.*

### 2. Chatbot Servisi (FastAPI)
Python bağımlılıklarını yükleyin ve servisi başlatın:
```powershell
cd chat
pip install -r requirements.txt
# Windows'ta emoji hatalarını önlemek için UTF-8 modunda başlatın:
$env:PYTHONUTF8=1; python -m backend.main
```
*Not: Modellerin ilk yüklemesi bilgisayar hızına göre 1-2 dakika sürebilir.*

### 3. Ön Yüz (Frontend)
PHP veya herhangi bir basit HTTP sunucusu ile 8001 portunda başlatın:
```powershell
cd frontend
php -S localhost:8001
```

---

## ⚙️ Konfigürasyon

`frontend/js/config.js` dosyasından API adreslerini kontrol edebilirsiniz:
- `API_URL`: PocketBase adresi (Varsayılan: `8090`)
- `CHATBOT_API_URL`: Chatbot servis adresi (Varsayılan: `8000`)

---

## 💡 Önemli Notlar ve İpuçları

- **Port Çakışması:** Eğer 8000 portu doluysa, Chatbot servisi başlamayabilir. Frontend'i mutlaka 8001 (veya farklı) bir portta çalıştırın.
- **Python Sürümü:** Proje Python 3.10+ ile test edilmiştir. Çok yeni sürümlerde (3.14+) kütüphane uyumluluk uyarıları alabilirsiniz.
- **Windows UTF-8:** Terminalde emojilerin ve Türkçe karakterlerin doğru görünmesi için `$env:PYTHONUTF8=1` komutu kritiktir.

---

## 🤝 Katkıda Bulunma

1. Bu depoyu fork edin.
2. Yeni bir feature branch açın (`git checkout -b feature/yeniOzellik`).
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`).
4. Branch'inizi push edin (`git push origin feature/yeniOzellik`).
5. Bir Pull Request oluşturun.
