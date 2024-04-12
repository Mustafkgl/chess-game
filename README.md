# Yapay Zeka Rakipli Satranç Oyunu

> 📖 **[English Documentation](README_EN.md)** | **[Türkçe Dokümantasyon](README.md)** ✓

**Python** ve **Pygame** kullanılarak geliştirilmiş, Alpha-Beta budaması ile güçlendirilmiş Minimax algoritması kullanan yapay zeka rakipli, tam fonksiyonlu bir tek oyunculu satranç uygulaması.

## Özellikler

- **Eksiksiz Satranç Uygulaması**: Rok, geçerken alma ve piyon terfisi dahil tüm standart satranç kuralları
- **Yapay Zeka Rakip**: Akıllı oyun için Alpha-Beta budaması ile Minimax algoritması
- **Üç Zorluk Seviyesi**: Kolay, Orta ve Zor
- **Profesyonel Görselleştirme**: Özel çizilmiş taş şekilleri, sinematik animasyonlar ve partikül efektleri
- **Kaybedilen Taşlar Paneli**: Yakalanan tüm taşları yan panelde görüntüleme
- **Akıcı Animasyonlar**: Easing fonksiyonları ile yumuşak hamle animasyonları ve görsel efektler
- **Çapraz Platform**: Linux (Fedora), Windows ve macOS'ta çalışır
- **Nesne Yönelimli Tasarım**: Soyut temel sınıflarla katı OOP prensipleri
- **Etkileşimli UI Kontrolleri**: Zorluk ayarları ve oyun kontrolü için tıklanabilir butonlar

## Proje Yapısı

```
satranc_proje/
│
├── main.py                 # Giriş noktası ve ana oyun döngüsü
├── requirements.txt        # Python bağımlılıkları
├── README.md              # Türkçe dokümantasyon (bu dosya)
├── README_EN.md           # İngilizce dokümantasyon
│
├── models/                # Oyun mantığı modelleri
│   ├── __init__.py
│   ├── piece.py          # Soyut Piece (Taş) temel sınıfı
│   ├── pieces.py         # Somut taş uygulamaları (Piyon, Kale, vb.)
│   ├── board.py          # Tahta durumu ve hamle doğrulama
│   └── game.py           # Oyun akışı yönetimi
│
├── ai/                    # Yapay zeka motoru
│   ├── __init__.py
│   └── engine.py         # Alpha-Beta budamalı Minimax
│
├── ui/                    # Görselleştirme
│   ├── __init__.py
│   ├── renderer.py        # Temel renderer
│   ├── advanced_renderer.py  # Modern renderer (özel taş şekilleri)
│   └── animations.py      # Animasyon sistemi
│
├── utils/                 # Yardımcılar ve sabitler
│   ├── __init__.py
│   └── constants.py      # Oyun sabitleri, enum'lar ve yapılandırma
│
└── assets/               # Opsiyonel: taş görselleri (PNG dosyaları)
    ├── white_pawn.png
    ├── white_rook.png
    ├── white_knight.png
    ├── white_bishop.png
    ├── white_queen.png
    ├── white_king.png
    ├── black_pawn.png
    ├── black_rook.png
    ├── black_knight.png
    ├── black_bishop.png
    ├── black_queen.png
    └── black_king.png
```

## Kurulum Talimatları (Fedora Linux)

### 1. Ön Koşullar

Python 3.8+ yüklü olduğundan emin olun:

```bash
python3 --version
```

### 2. Sanal Ortam Oluşturma

```bash
# Proje dizinine gidin
cd /home/fedora/satranc_proje

# Sanal ortam oluşturun
python3 -m venv venv

# Sanal ortamı etkinleştirin
source venv/bin/activate
```

### 3. Bağımlılıkları Yükleme

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Oyunu Çalıştırma

```bash
python3 main.py
```

### Hızlı Kurulum (Otomatik)

Alternatif olarak, kurulum scriptini kullanabilirsiniz:

```bash
chmod +x setup.sh
./setup.sh
source venv/bin/activate
python3 main.py
```

## Kurulum Talimatları (Windows)

```cmd
# Sanal ortam oluştur
python -m venv venv

# Sanal ortamı etkinleştir
venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt

# Oyunu çalıştır
python main.py
```

Veya `setup.bat` dosyasını çift tıklayarak otomatik kurulum yapabilirsiniz.

## Kurulum Talimatları (macOS)

```bash
# Sanal ortam oluştur
python3 -m venv venv

# Sanal ortamı etkinleştir
source venv/bin/activate

# Bağımlılıkları yükle
pip3 install -r requirements.txt

# Oyunu çalıştır
python3 main.py
```

## Nasıl Oynanır

### Kontroller

- **Sol Tık**: Taş seç ve hareket ettir
- **R**: Oyunu yeniden başlat
- **F**: Tahtayı çevir (oyuncu rengini değiştir)
- **1**: Yapay zeka zorluğunu Kolay yap
- **2**: Yapay zeka zorluğunu Orta yap
- **3**: Yapay zeka zorluğunu Zor yap
- **Q veya ESC**: Oyundan çık

### Oyun Kuralları

- **Standart Satranç Kuralları**: Oyun tüm resmi satranç kurallarını takip eder
- **Rok**: Şahı kaleye doğru iki kare hareket ettirerek rok atın (koşullar sağlandığında)
- **Geçerken Alma (En Passant)**: İki kare hareket etmiş rakip piyonunu yakalayın
- **Piyon Terfisi**: Bir piyon karşı tarafa ulaştığında, Vezir/Kale/Fil/At'a terfi etmek için Q/R/B/N tuşlarına basın

### Yapay Zeka Zorluk Seviyeleri

- **Kolay (Derinlik 1)**: Basit hamleler yapar, bazen rastgele - yeni başlayanlar için iyi
- **Orta (Derinlik 2)**: 2 hamle ileriye bakar - orta seviye zorluk
- **Zor (Derinlik 3)**: 3 hamle ileriye bakar - zorlu rakip

## Mimari

### Nesne Yönelimli Tasarım Prensipleri