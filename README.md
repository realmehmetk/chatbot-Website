# Ege Yapay Zeka Topluluğu Web Sitesi

Bu proje, Ege Yapay Zeka Topluluğu için geliştirilmiş resmi web sitesidir. Proje, modern bir frontend ve PocketBase tabanlı bir backend'den oluşmaktadır.

## Proje Yapısı

- **frontend/**: HTML, CSS ve JavaScript ile geliştirilmiş kullanıcı arayüzü.
- **backend/**: PocketBase veritabanı ve backend servisi.

## Hızlı Başlangıç

### Gereksinimler

- Docker (Backend için önerilen)
- Basit bir HTTP sunucusu (Frontend için)

### Kurulum

1.  **Backend'i Başlatın:**
    ```bash
    cd backend
    docker build -t egeai-backend .
    docker run -d -p 8090:8090 -v "${PWD}/pb_data:/pb/pb_data" egeai-backend
    ```

2.  **Frontend Ayarlarını Yapın:**
    `frontend/js/config.js` dosyasını açın ve API adresini güncelleyin (Localhost için varsayılan: `http://127.0.0.1:8090`).

3.  **Frontend'i Çalıştırın:**
    `frontend` klasöründeki dosyaları, kullandığınız kod editöründe yeni bir terminal açarak `cd frontend` ve ardından `php -S localhost:8001` komutlarını çalıştırın.

Daha detaylı bilgi için `frontend` ve `backend` klasörlerindeki README dosyalarına bakabilirsiniz.
