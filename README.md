# 🤖 Agentic AI Assistant

GPT-4 destekli basit bir agentic AI projesi. Docker kullanarak kolay kurulum ve çalıştırma imkanı sunar.

## ✨ Özellikler

- **GPT-4 Entegrasyonu**: OpenAI'nin en gelişmiş modeliyle konuşma
- **Modern Web Arayüzü**: Responsive ve kullanıcı dostu tasarım
- **Docker Desteği**: Kolay kurulum ve deployment
- **FastAPI Backend**: Hızlı ve modern Python web framework'ü
- **Real-time Chat**: Anlık mesajlaşma deneyimi

## 🚀 Kurulum

### Gereksinimler

- Docker ve Docker Compose
- OpenAI API Key

### Adım 1: Projeyi İndirin

```bash
git clone <repository-url>
cd emre-deneme
```

### Adım 2: Environment Dosyasını Ayarlayın

```bash
# .env dosyası oluşturun
cp .env.example .env

# .env dosyasını düzenleyip OpenAI API key'inizi ekleyin
OPENAI_API_KEY=your_openai_api_key_here
```

### Adım 3: Docker ile Çalıştırın

```bash
# Uygulamayı build edin ve çalıştırın
docker-compose up --build

# Arka planda çalıştırmak için
docker-compose up -d --build
```

### Adım 4: Uygulamayı Açın

Tarayıcınızda şu adrese gidin: http://localhost:8000

## 🛠️ Manuel Kurulum (Docker olmadan)

```bash
# Python sanal ortamı oluşturun
python -m venv venv

# Sanal ortamı aktive edin
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Bağımlılıkları yükleyin
pip install -r requirements.txt

# Environment değişkenlerini ayarlayın
export OPENAI_API_KEY=your_openai_api_key_here

# Uygulamayı çalıştırın
python main.py
```

## 📁 Proje Yapısı

```
emre-deneme/
├── main.py                 # Ana FastAPI uygulaması
├── requirements.txt        # Python bağımlılıkları
├── Dockerfile             # Docker image tanımı
├── docker-compose.yml     # Docker Compose konfigürasyonu
├── .env.example          # Environment değişkenleri örneği
└── README.md             # Bu dosya
```

## 🔧 API Endpoints

- `GET /` - Ana sayfa (Web arayüzü)
- `POST /chat` - Chat mesajları için API endpoint
- `GET /health` - Sağlık kontrolü

## 🌟 Kullanım

1. Uygulamayı başlattıktan sonra http://localhost:8000 adresine gidin
2. Chat kutusuna mesajınızı yazın
3. "Gönder" butonuna tıklayın veya Enter tuşuna basın
4. AI asistanının yanıtını bekleyin

## 🔒 Güvenlik

- OpenAI API key'inizi `.env` dosyasında saklayın
- `.env` dosyasını asla version control'e eklemeyin
- Production ortamında environment değişkenlerini güvenli şekilde yönetin

## 🐛 Sorun Giderme

### "OpenAI API key not configured" hatası
- `.env` dosyasında `OPENAI_API_KEY` değişkeninin doğru ayarlandığından emin olun

### Docker build hatası
- Docker'ın çalıştığından emin olun
- `docker-compose down` sonrasında `docker-compose up --build` komutunu tekrar çalıştırın

### Port 8000 kullanımda hatası
- Başka bir uygulama 8000 portunu kullanıyor olabilir
- `docker-compose.yml` dosyasında port numarasını değiştirin

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🤝 Katkıda Bulunma

1. Bu repository'yi fork edin
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## 📞 İletişim

Sorularınız için issue oluşturun veya pull request gönderin.
