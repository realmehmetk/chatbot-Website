# Ege Yapay Zeka Topluluğu - Backend

Bu klasör, projenin veritabanı ve API servisi olan PocketBase'i içerir.

## Teknolojiler

- **PocketBase**: Go ile yazılmış, gerçek zamanlı backend servisi.
- **Docker**: Uygulamanın konteynerize edilmesi için.

## Kurulum

### Docker ile Çalıştırma (Önerilen)

Backend'i her ortamda sorunsuz çalıştırmak için Docker kullanın.

1.  **Docker İmajını Oluşturun:**
    ```bash
    docker build -t egeai-backend .
    ```

2.  **Konteyneri Başlatın:**
    ```bash
    docker run -d \
      --name egeai-backend \
      -p 8090:8090 \
      -v $(pwd)/pb_data:/pb/pb_data \
      egeai-backend
    ```
    *Not: `-v` parametresi verilerin kalıcı olmasını sağlar.*

### Manuel Çalıştırma

Eğer Docker kullanmıyorsanız, işletim sisteminize uygun PocketBase sürümünü indirip bu klasöre atabilir ve şu komutla çalıştırabilirsiniz:

```bash
./pocketbase serve
```

## Yönetim Paneli

Backend çalıştığında yönetim paneline şu adresten erişebilirsiniz:

`http://127.0.0.1:8090/_/`

Buradan veritabanı koleksiyonlarını, kullanıcıları ve diğer ayarları yönetebilirsiniz.
