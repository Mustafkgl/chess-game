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

Bu proje, endüstri standartlarında **katı OOP prensipleri** ve **SOLID ilkeleri** ile geliştirilmiştir:

#### SOLID Prensipleri

1. **Single Responsibility Principle (Tek Sorumluluk)**:
   - Her sınıf tek bir sorumluluğa sahiptir
   - `Board`: Sadece tahta durumunu yönetir
   - `ChessAI`: Sadece yapay zeka kararlarını verir
   - `ModernChessRenderer`: Sadece görselleştirme yapar
   - `AnimationManager`: Sadece animasyonları yönetir

2. **Open/Closed Principle (Açık/Kapalı)**:
   - Sınıflar genişletmeye açık, değişikliğe kapalı
   - Yeni taş tipleri eklemek için `Piece` abstract base class'ından türetme yeterli
   - Mevcut kodu değiştirmeye gerek yok

3. **Liskov Substitution Principle (Liskov Yerine Geçme)**:
   - Tüm `Piece` alt sınıfları birbirlerinin yerine kullanılabilir
   - `Board.get_piece()` herhangi bir `Piece` türevini döndürebilir
   - Polimorfizm sayesinde her taş tipi aynı interface'i kullanır

4. **Interface Segregation Principle (Arayüz Ayrımı)**:
   - Abstract base class'lar sadece gerekli metodları zorlar
   - `Piece` sadece `get_valid_moves()` ve `get_legal_moves()` metodlarını gerektirir
   - Gereksiz metod dayatması yok

5. **Dependency Inversion Principle (Bağımlılık Tersine Çevirme)**:
   - Üst seviye modüller alt seviye modüllere bağımlı değil
   - `Game` sınıfı somut `Pawn`, `Rook` sınıflarına değil, `Piece` abstraction'ına bağımlı
   - Dependency injection ile loose coupling sağlanmış

#### OOP İlkeleri Uygulamaları

**1. Encapsulation (Kapsülleme)**:
```python
class Piece:
    def __init__(self, color, position, piece_type):
        self._color = color          # Private attribute
        self._position = position    # Private attribute
        self._has_moved = False      # Private state
        self._piece_type = piece_type

    @property
    def color(self):
        """Kontrollü okuma erişimi"""
        return self._color

    @property
    def position(self):
        """Position getter"""
        return self._position

    @position.setter
    def position(self, value):
        """Position setter - has_moved tracking ile"""
        if value != self._position and not self._has_moved:
            self._has_moved = True
        self._position = value
```

**2. Abstraction (Soyutlama)**:
```python
from abc import ABC, abstractmethod

class Piece(ABC):
    """Soyut temel sınıf - doğrudan instantiate edilemez"""

    @abstractmethod
    def get_valid_moves(self, board) -> List[Tuple[int, int]]:
        """Alt sınıflar tarafından override edilmesi ZORUNLU"""
        pass
```

**3. Inheritance (Kalıtım)**:
```python
# Tüm taş sınıfları Piece'den türer
class Queen(Piece):
    def get_valid_moves(self, board):
        # Vezir = Kale + Fil hareketleri
        moves = []
        moves.extend(self._get_rook_moves(board))
        moves.extend(self._get_bishop_moves(board))
        return moves
```

**4. Polymorphism (Çok Biçimlilik)**:
```python
# Aynı metod farklı davranışlar sergiler
def get_all_legal_moves(board, color):
    moves = []
    for piece in board.get_pieces(color):
        # Her piece tipi kendi get_legal_moves() metodunu kullanır
        # Runtime'da doğru metod çağrılır (dynamic dispatch)
        moves.extend(piece.get_legal_moves(board))
    return moves
```

**5. Composition (Bileşim)**:
```python
class Game:
    def __init__(self):
        self._board = Board()              # HAS-A ilişkisi
        self._ai = ChessAI()               # HAS-A ilişkisi
        self._move_history = []            # HAS-A ilişkisi

class ModernChessRenderer:
    def __init__(self, screen):
        self._anim_manager = AnimationManager()  # HAS-A ilişkisi
        self._button_manager = ButtonManager()   # HAS-A ilişkisi
```

#### Design Patterns (Tasarım Desenleri)

**1. Template Method Pattern**:
```python
class Piece(ABC):
    def get_legal_moves(self, board):
        """Template method - algoritma iskeleti"""
        valid_moves = self.get_valid_moves(board)  # Abstract metod
        legal_moves = [
            move for move in valid_moves
            if board._is_move_legal(self, move)    # Ortak doğrulama
        ]
        return legal_moves
```

**2. Strategy Pattern**:
```python
class ChessAI:
    def __init__(self, color, difficulty=Difficulty.MEDIUM):
        self._difficulty = difficulty  # Strateji seçimi

    def get_best_move(self, board):
        if self._difficulty == Difficulty.EASY:
            return self._get_random_move(board)  # Rastgele strateji
        else:
            return self._minimax_move(board)     # Minimax strateji
```

**3. Facade Pattern**:
```python
class Game:
    """Karmaşık alt sistemleri basit interface arkasına gizler"""
    def make_move(self, row, col, promotion_type=None):
        # Board, validation, AI gibi sistemleri koordine eder
        if self._game_state != GameState.PLAYING:
            return False

        if not self.selected_piece:
            return False

        # Karmaşık iç mantık basit API arkasında
        success = self._board.move_piece(...)
        if success:
            self._update_game_state()
            self._check_game_over()
        return success
```

**4. Factory Pattern**:
```python
class Board:
    def _create_piece(self, piece_type, color, position):
        """Factory method - piece oluşturma"""
        if piece_type == PieceType.PAWN:
            return Pawn(color, position)
        elif piece_type == PieceType.ROOK:
            return Rook(color, position)
        # ... diğer piece tipleri
```

**5. Observer Pattern (Implicit)**:
```python
class Game:
    def _update_game_state(self):
        """State değiştiğinde ilgili bileşenler güncellenir"""
        if self._board.is_king_in_check(self.current_turn):
            self._game_state = GameState.CHECK
        # Renderer bu state'i okur ve UI'ı günceller
```

### UML Sınıf Diyagramı

```mermaid
classDiagram
    %% Abstract Base Class
    class Piece {
        <<abstract>>
        -_color: PieceColor
        -_position: Tuple[int, int]
        -_has_moved: bool
        -_piece_type: PieceType
        +get_valid_moves(board)* List~Tuple~
        +get_legal_moves(board) List~Tuple~
        +color() PieceColor
        +position() Tuple
        +has_moved() bool
    }

    %% Concrete Pieces
    class Pawn {
        -_en_passant_vulnerable: bool
        +get_valid_moves(board) List~Tuple~
        -_can_move_forward(board, steps) bool
        -_can_capture_diagonally(board) List~Tuple~
        -_can_en_passant(board) List~Tuple~
    }

    class Rook {
        +get_valid_moves(board) List~Tuple~
        -_get_line_moves(board, directions) List~Tuple~
    }

    class Knight {
        +get_valid_moves(board) List~Tuple~
    }

    class Bishop {
        +get_valid_moves(board) List~Tuple~
        -_get_diagonal_moves(board) List~Tuple~
    }

    class Queen {
        +get_valid_moves(board) List~Tuple~
        -_get_rook_moves(board) List~Tuple~
        -_get_bishop_moves(board) List~Tuple~
    }

    class King {
        +get_valid_moves(board) List~Tuple~
        -_can_castle_kingside(board) bool
        -_can_castle_queenside(board) bool
    }

    %% Board Management
    class Board {
        -_grid: List~List~
        -_captured_pieces: List~Piece~
        -_last_move: Tuple
        +get_piece(row, col) Piece
        +set_piece(row, col, piece)
        +move_piece(from_pos, to_pos) bool
        +get_all_pieces(color) List~Piece~
        +is_king_in_check(color) bool
        +is_checkmate(color) bool
        +is_stalemate(color) bool
        -_is_square_under_attack(pos, color) bool
        -_is_move_legal(piece, target) bool
        -_find_king(color) Tuple
    }

    %% Game Logic
    class Game {
        -_board: Board
        -_ai: ChessAI
        -_current_turn: PieceColor
        -_game_state: GameState
        -_selected_piece: Piece
        -_valid_moves: List~Tuple~
        -_player_color: PieceColor
        -_move_history: List
        +select_piece(row, col) bool
        +make_move(row, col) bool
        +make_ai_move() Tuple
        +is_game_over() bool
        +reset()
        -_update_game_state()
        -_switch_turn()
    }

    %% AI Engine
    class ChessAI {
        -_color: PieceColor
        -_difficulty: Difficulty
        -_nodes_evaluated: int
        +get_best_move(board) Tuple
        -_minimax(board, depth, alpha, beta, maximizing) int
        -_evaluate_board(board) int
        -_get_piece_value(piece) int
        -_get_position_value(piece) int
        -_get_mobility_bonus(board, color) int
    }

    %% Rendering System
    class ModernChessRenderer {
        -_screen: Surface
        -_anim_manager: AnimationManager
        -_button_manager: ButtonManager
        -_colors: dict
        +render(game, mouse_pos)
        +animate_move(from_pos, to_pos, is_capture)
        +update(dt)
        -_draw_board()
        -_draw_pieces(game)
        -_draw_captured_pieces(game)
        -_draw_ui_buttons()
        -_draw_piece_modern_fallback(piece, x, y)
    }

    %% Animation System
    class AnimationManager {
        -piece_animations: dict
        -scale_animations: dict
        -particle_system: ParticleSystem
        +animate_piece_move(key, start, end, duration)
        +animate_piece_scale(key, start_scale, end_scale)
        +emit_capture_effect(x, y)
        +update(dt)
        +is_animating() bool
    }

    class ParticleSystem {
        -particles: List~Particle~
        +emit_burst(x, y, count, color)
        +emit_trail(x, y, count, color)
        +update(dt)
        +render(surface)
    }

    class Particle {
        +x: float
        +y: float
        +vx: float
        +vy: float
        +lifetime: float
        +color: Tuple
        +size: float
        +update(dt)
        +is_alive() bool
    }

    %% Enums
    class PieceColor {
        <<enumeration>>
        WHITE
        BLACK
        +opposite() PieceColor
    }

    class PieceType {
        <<enumeration>>
        PAWN
        ROOK
        KNIGHT
        BISHOP
        QUEEN