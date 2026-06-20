# Архитектура SUPER MAX 3×3 Ensemble

## Общая схема

```
Пользователь: задача + режим (normal/full/offline)
    │
    ▼
┌────────────────────────────────────────────────────────────┐
│                   ДИСПЕТЧЕР (super_max_run.py)             │
│  • Принимает задачу и режим                                │
│  • Выбирает рабочих по режиму (9 / 9+1 / 6)                │
│  • Запускает последовательно: LM Studio → Ollama → OZ      │
│  • Формирует промпт для арбитра                            │
└───────────────────────┬────────────────────────────────────┘
    │
    ├──── LM Studio (3+1 локальных) ────┐
    │   A: GPT-OSS 120B                 │
    │   B: Qwen3.6-Claude4.7 🏆         │
    │   C: Qwen3-Coder-Next             │
    │   J: Qwen3.5-122B-abliterated 💪  │
    ├──── Ollama Cloud (3 облачных) ────┤
    │   F: GLM 4.7 756B                 │
    │   G: Qwen3-Coder 480B ⚡           │
    │   H: MiniMax M3                   │
    ├──── OpenCode Zen (3 облачных) ────┤
    │   D: DeepSeek V4 Flash            │
    │   E: Big Pickle                   │
    │   I: Mimo V2.5                    │
    └──────────┬───────────────────────-┘
               │
               ▼
    ┌─────────────────────────────────────┐
    │           СУПЕР-АРБИТР               │
    │                                     │
    │  🏆 nemotron-3-ultra-free (550B)    │
    │     или fallback:                   │
    │  🔄 qwen3.5-122b-abliterated (122B) │
    └──────────────┬──────────────────────┘
                   │
                   ▼
        ┌─────────────────────┐
        │   ИТОГОВОЕ РЕШЕНИЕ  │
        │   + рейтинг A-I     │
        │   + обоснование     │
        └─────────────────────┘
```

## Компоненты

### 1. Диспетчер (super_max_run.py)

Роль: координация всех рабочих и арбитра.

Особенности:
- LM Studio — последовательная ротация (одна модель в 16GB VRAM)
- Ollama Cloud — последовательно (cloud rate limit не пускает параллельно)
- OpenCode Zen — последовательно (через hermes chat)
- Арбитр — первичный облачный, fallback локальный

### 2. Рабочие модели

**LM Studio (локальные):**
- Требуют загрузки в VRAM (lms load)
- GPT-OSS 120B — auto-load через API (lms load не работает из-за конфликта имён)
- Остальные — lms load

**Ollama Cloud (облачные):**
- Работают через localhost:11434 (Ollama Desktop)
- Требуют суффикс `:cloud`
- Rate limit: ~20 запросов/мин
- Не могут работать параллельно — HTTP 400 при 3 одновременных

**OpenCode Zen (облачные):**
- Встроены в Hermes Agent
- Работают через `hermes chat --provider opencode-zen`
- Бесплатно, без API-ключа
- Скорость: 3-50s

### 3. Арбитр

**Основной (nemotron-3-ultra-free):**
- 550B параметров, 1M контекст
- Доступен через OpenCode Zen
- Требует ПОЛНЫЙ КОД (не описания!)
- Время: ~150s на 9 решений

**Fallback (qwen3.5-122b-abliterated):**
- 122B, abliterated (без цензуры)
- max_tokens=6000+, timeout=1200s
- Channel Error при timeout — retry решает

### 4. Поток данных

```
Задача (текст)
  → [Диспетчер] выбирает режим (normal/full/offline)
    → [LM Studio] load → query → unload (повтор 3-4 раза)
    → [Ollama Cloud] query × 3 последовательно
    → [OpenCode Zen] hermes chat × 3 последовательно
    → [Арбитр] получает все решения → VERDICT
  → [Диспетчер] выводит итоговую таблицу + вердикт
```

## Технические детали

### LM Studio

- Порт: 1234
- VRAM: 16 GB (одна модель за раз)
- Загрузка: 10-160s (зависит от размера)

### Ollama Cloud

- Порт: 11434
- Эндпоинт: `/api/generate`
- Формат: `{"model":"...:cloud","prompt":"...","stream":false}`

### OpenCode Zen

- Провайдер: opencode-zen
- Команда: `hermes chat -q "..." --provider opencode-zen -m model`

## Ограничения

- 16 GB VRAM → только одна локальная модель за раз
- Ollama Cloud rate limit → последовательные запросы
- 122B модель → 69 GB с offload, требует 1200s timeout
- Channel Error → retry или перезагрузка модели
