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
        KING
    }

    class GameState {
        <<enumeration>>
        PLAYING
        CHECK
        CHECKMATE
        STALEMATE
    }

    class Difficulty {
        <<enumeration>>
        EASY
        MEDIUM
        HARD
    }

    %% Relationships - Inheritance
    Piece <|-- Pawn
    Piece <|-- Rook
    Piece <|-- Knight
    Piece <|-- Bishop
    Piece <|-- Queen
    Piece <|-- King

    %% Relationships - Composition (Strong ownership)
    Game *-- Board
    Game *-- ChessAI
    ModernChessRenderer *-- AnimationManager
    AnimationManager *-- ParticleSystem
    ParticleSystem *-- Particle

    %% Relationships - Aggregation (Weak ownership)
    Board o-- Piece
    Game o-- Piece

    %% Relationships - Association
    Game --> GameState
    Game --> PieceColor
    ChessAI --> Difficulty
    Piece --> PieceColor
    Piece --> PieceType
    ChessAI ..> Board : uses
    ModernChessRenderer ..> Game : uses
    Board ..> Piece : manages

    %% Relationships - Dependency
    Pawn ..> Board : depends on
    Rook ..> Board : depends on
    Knight ..> Board : depends on
    Bishop ..> Board : depends on
    Queen ..> Board : depends on
    King ..> Board : depends on
```

### UML Sekans Diyagramı - Oyun Akışı

```mermaid
sequenceDiagram
    actor Player
    participant Main as ChessGame
    participant Game as Game
    participant Board as Board
    participant Piece as Piece
    participant AI as ChessAI
    participant Renderer as ModernChessRenderer
    participant Anim as AnimationManager

    Player->>Main: Click on piece (row, col)
    Main->>Game: select_piece(row, col)
    Game->>Board: get_piece(row, col)
    Board-->>Game: Returns Piece object
    Game->>Piece: get_legal_moves(board)
    Piece->>Piece: get_valid_moves(board)
    Piece->>Board: _is_move_legal(piece, move)
    Board-->>Piece: Returns legal status
    Piece-->>Game: Returns List[moves]
    Game-->>Main: Returns True (piece selected)
    Main->>Renderer: animate_piece_selection(pos)
    Renderer->>Anim: animate_piece_scale(key, 1.0, 1.2)

    Note over Player,Anim: Player selects destination

    Player->>Main: Click on destination (row, col)
    Main->>Game: make_move(row, col)
    Game->>Board: move_piece(from_pos, to_pos)
    Board->>Board: Validate move is legal
    Board->>Board: Execute move (update grid)
    Board->>Board: Check special moves (castling, en passant)
    Board-->>Game: Returns True (success)
    Game->>Game: _update_game_state()
    Game->>Board: is_king_in_check(opponent_color)
    Board-->>Game: Returns check status
    Game->>Game: _switch_turn()
    Game-->>Main: Returns True

    Main->>Renderer: animate_move(from, to, is_capture)
    Renderer->>Anim: animate_piece_move(key, start, end, 0.6s)

    alt If capture occurred
        Renderer->>Anim: emit_capture_effect(x, y)
        Anim->>Anim: Create 30 particles with physics
    end

    Note over Main,Anim: Animation plays (0.6 seconds)

    loop Every frame
        Main->>Renderer: update(dt)
        Renderer->>Anim: update(dt)
        Anim->>Anim: Update particle physics
        Anim->>Anim: Update piece positions
        Main->>Renderer: render(game, mouse_pos)
        Renderer->>Renderer: Draw board, pieces, UI
    end

    Note over AI: AI's turn begins

    Main->>Game: is_ai_turn()
    Game-->>Main: True
    Main->>Game: make_ai_move()
    Game->>AI: get_best_move(board)
    AI->>AI: _minimax(board, depth, alpha, beta, True)

    loop Recursive tree search
        AI->>Board: Generate all legal moves
        AI->>AI: Evaluate positions
        AI->>AI: Alpha-Beta pruning
    end

    AI-->>Game: Returns (best_from, best_to)
    Game->>Board: move_piece(best_from, best_to)
    Board-->>Game: Success
    Game->>Game: _update_game_state()
    Game-->>Main: Returns (from_pos, to_pos)

    Main->>Renderer: animate_move(from, to, is_capture)
    Renderer->>Anim: animate_piece_move(...)

    alt If game over (checkmate/stalemate)
        Game->>Board: is_checkmate(color)
        Board-->>Game: True
        Game->>Game: Set game_state = CHECKMATE
        Main->>Renderer: draw_game_over_overlay(game)
    end
```

### Sınıflar Arası İlişki Tipleri

**1. Inheritance (Kalıtım) - "IS-A"**:
- `Pawn IS-A Piece`
- `Queen IS-A Piece`
- Tüm somut taş sınıfları `Piece` abstract class'ından türer

**2. Composition (Bileşim) - "HAS-A" (Strong)**:
- `Game HAS-A Board` (Game silinirse Board da silinir)
- `Game HAS-A ChessAI` (Güçlü sahiplik)
- `ModernChessRenderer HAS-A AnimationManager`

**3. Aggregation (Toplama) - "HAS-A" (Weak)**:
- `Board HAS-A Piece[]` (Board silinse de Piece'ler var olabilir)
- Piece'ler Board'dan bağımsız olarak var olabilir

**4. Association (İlişkilendirme)**:
- `Game` → `GameState` (Game bir state'e sahip)
- `ChessAI` → `Difficulty` (AI bir difficulty seviyesine sahip)

**5. Dependency (Bağımlılık)**:
- `ChessAI` depends on `Board` (Board değişirse AI etkilenir)
- `ModernChessRenderer` depends on `Game` (Render için game state gerekli)

### Mimari Katmanları

```
┌─────────────────────────────────────────────────┐
│         Presentation Layer (UI)                  │
│  - ModernChessRenderer                           │
│  - AnimationManager, ParticleSystem              │
│  - Event handling (ChessGame main loop)          │
└─────────────────┬───────────────────────────────┘
                  │ uses
┌─────────────────▼───────────────────────────────┐
│         Application Layer (Logic)                │
│  - Game (Orchestration & Flow Control)           │
│  - ChessAI (Decision Making)                     │
└─────────────────┬───────────────────────────────┘
                  │ uses
┌─────────────────▼───────────────────────────────┐
│         Domain Layer (Core Business Logic)       │
│  - Board (State Management & Validation)         │
│  - Piece (Abstract), Pawn, Rook, etc.            │
│  - Move validation, Check detection              │
└─────────────────┬───────────────────────────────┘
                  │ uses
┌─────────────────▼───────────────────────────────┐
│         Infrastructure Layer                     │
│  - Constants (PieceType, PieceColor, etc.)       │
│  - Configuration values                          │
│  - Utility functions                             │
└─────────────────────────────────────────────────┘
```

**Katman İlkeleri**:
- Üst katmanlar alt katmanlara bağımlı olabilir
- Alt katmanlar üst katmanları bilmez (Dependency Inversion)
- Her katman kendi sorumluluğuna odaklanır (Separation of Concerns)

### Yapay Zeka Uygulaması

Yapay zeka **Alpha-Beta budamalı Minimax algoritması** kullanır:

- **Minimax**: Optimal hamleleri bulmak için oyun ağacını keşfeder
- **Alpha-Beta Budama**: Nihai kararı etkilemeyecek dalları budayarak aramayı optimize eder
- **Değerlendirme Fonksiyonu**: Taş-kare tabloları kullanarak materyal avantajını ve pozisyonel oyunu dikkate alır

### Kod Yapısı Özellikleri

#### Soyutlama ve Polimorfizm

```python
# Her taş tipi get_valid_moves() metodunu farklı şekilde uygular
class Pawn(Piece):
    def get_valid_moves(self, board):
        # Piyon'a özgü hareket mantığı
        pass

class Knight(Piece):
    def get_valid_moves(self, board):
        # At'a özgü hareket mantığı (L şeklinde)
        pass
```

#### Kapsülleme

```python
class Piece:
    def __init__(self, color, position, piece_type):
        self._color = color          # Private özellik
        self._position = position    # Private özellik
        self._has_moved = False      # Private durum

    @property
    def color(self):
        return self._color  # Kontrollü erişim
```

#### Bağımlılık Yönetimi

```python
# TYPE_CHECKING ile döngüsel import'ları önleme
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .board import Board
```

## Detaylı Özellikler

### 1. Eksiksiz Satranç Kuralları

#### Özel Hamleler

- **Rok Atma (Castling)**:
  - Kısa rok (sağ taraf)
  - Uzun rok (sol taraf)
  - Şah şakta değilse, geçtiği kareler tehdit altında değilse ve şah ile kale hareket etmemişse mümkündür

- **Geçerken Alma (En Passant)**:
  - Bir piyon iki kare ilerlediğinde, yan taraftaki rakip piyon bir sonraki hamlede onu yakalayabilir
  - Otomatik olarak algılanır ve yasal hamleler arasında gösterilir

- **Piyon Terfisi**:
  - Piyon karşı tarafa ulaştığında terfi seçeneği sunulur
  - Q (Vezir), R (Kale), B (Fil), N (At) tuşlarıyla seçim yapılır
  - Varsayılan olarak Vezir seçilir (Yapay zeka her zaman Vezir seçer)

#### Oyun Sonu Koşulları

- **Şah Mat**: Şah tehdit altında ve kaçış yok
- **Pat**: Şah tehdit altında değil ama yasal hamle yok
- **Otomatik algılama**: Her hamlede kontrol edilir

### 2. Yapay Zeka Sistemi

#### Minimax Algoritması

```python
def _minimax(self, board, depth, alpha, beta, maximizing):
    # Temel durum: derinlik sıfır veya oyun bitti
    if depth == 0:
        return self._evaluate_board(board)

    # Rekursif arama ile en iyi hamleyi bul
    # Alpha-beta budama ile %50-70 düğüm azaltma
```

#### Değerlendirme Fonksiyonu

1. **Materyal Değeri**:
   - Piyon: 100
   - At: 320
   - Fil: 330
   - Kale: 500
   - Vezir: 900
   - Şah: 20000

2. **Pozisyonel Bonuslar**:
   - Her taş tipi için özel pozisyon tabloları
   - Merkez kontrolü ödüllendirilir
   - Gelişmiş taşlar bonus alır

3. **Hareketlilik Bonusu**:
   - Daha fazla yasal hamle = daha iyi pozisyon
   - Taş başına hareket sayısı * 5 puan

### 3. Kullanıcı Arayüzü

#### Görsel Geri Bildirim

- **Tahta**: Profesyonel gradyan arka plan ile klasik açık/koyu kare deseni
- **Özel Taş Şekilleri**: Her taş tipi için pygame.draw ile çizilmiş profesyonel şekiller
- **Kaybedilen Taşlar Paneli**: Sağ tarafta 200px genişliğinde panel, tüm yakalanan taşları gösterir
- **Seçili Taş**: Sarı yarı saydam vurgulama ve ölçeklendirme animasyonu
- **Yasal Hamleler**: Yeşil dairesel göstergeler ve hover efektleri
- **Şah**: Kırmızı yarı saydam vurgulama
- **Koordinatlar**: Tahta kenarlarında satır numaraları ve sütun harfleri
- **Sinematik Animasyonlar**: Easing fonksiyonları ile yumuşak hamle animasyonları (0.6s)
- **Partikül Efektleri**: Taş yakalandığında patlama efektleri

#### Durum Çubuğu

- Mevcut sıra (Beyaz/Siyah)
- Oyun durumu (Şah, Şah Mat, Pat)
- Hamle sayacı
- Yapay zeka zorluk seviyesi
- Oyuncu rengi

#### Oyun Sonu Ekranı

- Yarı saydam overlay
- Kazanan/beraberlik mesajı
- Yeniden başlatma talimatları

## Opsiyonel: Taş Görsellerini Ekleme

Oyun varsayılan olarak **profesyonel pygame.draw şekilleri** ile çalışır (her taş tipi için özel çizilmiş şekiller). İsterseniz bunların yerine PNG görselleri de kullanabilirsiniz:

1. Satranç taş görsellerini indirin (örn. Wikimedia Commons'tan)
2. `assets/` klasörüne şu isimlerle yerleştirin:
   - `white_pawn.png`, `white_rook.png`, `white_knight.png`, `white_bishop.png`, `white_queen.png`, `white_king.png`
   - `black_pawn.png`, `black_rook.png`, `black_knight.png`, `black_bishop.png`, `black_queen.png`, `black_king.png`
3. Oyun otomatik olarak algılar ve kullanır!

### Görsel Kaynakları

- **Wikimedia Commons**: https://commons.wikimedia.org/wiki/Category:SVG_chess_pieces
- **OpenGameArt.org**: https://opengameart.org/
- **itch.io**: https://itch.io/game-assets/free

### Görsel Özellikleri

- **Format**: Şeffaflıklı PNG (önerilen)
- **Boyut**: Herhangi bir boyut (otomatik olarak 70x70 piksel'e ölçeklenir)
- **Önerilen Boyut**: En iyi kalite için 70x70 veya 128x128 piksel
- **Stil**: Tercih ettiğiniz herhangi bir stil (klasik, modern, minimalist, vb.)

Detaylar için `assets/README.md` dosyasına bakın.

## Çapraz Platform Uyumluluğu

Kod çapraz platform olacak şekilde tasarlanmıştır:

- Dosya yolları için `os.path.join()` kullanır
- Pygame platforma özgü farkları halleder
- Platforma özgü bağımlılık yok

## Geliştirme

### Test Çalıştırma

Oyunu testlerle genişletmek için `tests/` dizini ekleyebilirsiniz:

```bash
pytest tests/
```

### Kod Stili

Proje PEP 8 konvansiyonlarını takip eder. Kod stilini kontrol etmek için:

```bash
pip install flake8
flake8 .
```

### Kod Organizasyonu

```
models/     → Oyun mantığı (taş kuralları, tahta, hamle doğrulama)
ai/         → Yapay zeka motoru (Minimax, değerlendirme)
ui/         → Görselleştirme (Pygame render)
utils/      → Sabitler, enum'lar, yardımcı fonksiyonlar
```

## Sorun Giderme

### Sorun: Fedora'da Pygame penceresi görünmüyor

SDL bağımlılıklarını yüklemeyi deneyin:
```bash
sudo dnf install SDL2 SDL2_image SDL2_mixer SDL2_ttf
```

### Sorun: "No module named pygame" hatası

Sanal ortamınızın etkin olduğundan ve pygame'in yüklü olduğundan emin olun:
```bash
source venv/bin/activate
pip install pygame
```

### Sorun: Oyun yavaş çalışıyor

Yapay zeka zorluk seviyesini azaltmayı deneyin (Kolay modu için 1'e basın).

### Sorun: "Permission denied" hatası (Linux)

Setup script'ine çalıştırma izni verin:
```bash
chmod +x setup.sh
```

## Performans Özellikleri

### Yapay Zeka Performansı

- **Kolay (Derinlik 1)**: ~100-500 düğüm, <0.1 saniye
- **Orta (Derinlik 2)**: ~1,000-5,000 düğüm, ~0.2-0.5 saniye
- **Zor (Derinlik 3)**: ~10,000-50,000 düğüm, ~1-3 saniye

Alpha-Beta budama ortalama %50-70 düğüm azaltma sağlar.

### Bellek Kullanımı

- Temel oyun: ~10-20 MB RAM
- Yapay zeka araması: Derinlik başına ~5-10 MB ek

## Teknik Detaylar

### Dosya Açıklamaları

| Dosya | Satır Sayısı | Amaç |
|-------|-------------|------|
| `models/piece.py` | ~130 | Soyut temel sınıf |
| `models/pieces.py` | ~240 | 6 taş uygulaması |
| `models/board.py` | ~370 | Tahta mantığı |
| `models/game.py` | ~250 | Oyun akışı |
| `ai/engine.py` | ~220 | Yapay zeka motoru |
| `ui/renderer.py` | ~280 | Temel renderer |
| `ui/advanced_renderer.py` | ~650 | Modern renderer (özel şekiller, UI) |
| `ui/animations.py` | ~400 | Animasyon sistemi |
| `utils/constants.py` | ~150 | Yapılandırma |
| `main.py` | ~300 | Ana döngü ve kontroller |

**Toplam**: ~3,000+ satır Python kodu

### Kullanılan Tasarım Desenleri

1. **Abstract Factory**: Taş oluşturma (`_create_piece` metodu)
2. **Template Method**: `Piece.get_valid_moves()` soyut metodu
3. **Strategy**: Farklı zorluk seviyeleri için değiştirilebilir yapay zeka stratejisi
4. **Observer**: Oyun durumu değişikliklerinde UI güncelleme
5. **Singleton**: Global sabitler (utils/constants.py)

---

## Başlangıç

**Hızlı başlatma**:

```bash
cd /home/fedora/satranc_proje
./setup.sh
source venv/bin/activate
python3 main.py
```

**Oyunun tadını çıkarın!** ♟️🎮

---

## Sıkça Sorulan Sorular

### Yapay zeka nasıl çalışıyor?

Yapay zeka, her olası hamlenin gelecekteki sonuçlarını değerlendiren Minimax algoritmasını kullanır. Alpha-Beta budama, incelenmesi gereken pozisyon sayısını önemli ölçüde azaltır.

### Neden piyon otomatik Vezir'e terfi etti?

Klavyede bir tuşa basmadıysanız, varsayılan olarak Vezir seçilir. Farklı bir taş seçmek için Q/R/B/N tuşlarına basın.

### Oyun kasılıyor veya donuyor mu?

Zor seviyede yapay zeka düşünürken kısa bir gecikme normaldir (1-3 saniye). Daha hızlı oyun için Kolay veya Orta seviyeyi deneyin.

### Kendi renkleriyle oynayabilir miyim?

Evet! F tuşuna basarak tahtayı çevirebilir ve renklerinizi değiştirebilirsiniz.

### Hareketimi geri alabilir miyim?

Şu anda hayır, ancak bu gelecekteki bir geliştirme olarak eklenebilir.

---

**Satranç keyfinize bakın!** 🇹🇷 ♟️

<!-- updated 32 -->
<!-- updated 33 -->
<!-- updated 32 -->
<!-- updated 33 -->
<!-- updated 115 -->
<!-- updated 116 -->
<!-- updated 117 -->
<!-- updated 118 -->
<!-- updated 119 -->