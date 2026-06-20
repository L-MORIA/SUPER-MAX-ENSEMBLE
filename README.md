# SUPER MAX 3×3 Coding Ensemble

**9+1 рабочих моделей × 3 провайдера + 2 арбитра = максимальная мощность для кодинга.**

Скил для [Hermes Agent](https://hermes-agent.nousresearch.com), реализующий супер-ансамбль локальных (LM Studio) и облачных (Ollama Cloud + OpenCode Zen) LLM с супер-арбитром и fallback-арбитром.

## Возможности

- 🤖 **9+1 рабочих моделей** — 3 локальных + 3 Ollama Cloud + 3 OpenCode Zen + 122B опционально
- 🏆 **Супер-арбитр Nemotron-3 Ultra** — 550B, 1M контекст, глубокий анализ
- 🔄 **Fallback арбитр** — Qwen3.5-122B-abliterated для офлайн-режима
- ⚡ **~7 мин на задачу** (обычный режим)
- 🏆 **~15 мин** (полный режим с 122B)
- 🔌 **~20 мин** (офлайн на локальных моделях)
- 🎯 **3 провайдера × 3 модели = максимальный diversity**

## Быстрый старт

### 1. Установка скила

```bash
# Из репозитория
hermes skills install https://github.com/L-MORIA/super-max-ensemble/raw/main/SKILL.md
```

### 2. Запуск

```bash
/skill super-max-coding-ensemble
```

### 3. Режимы

```bash
# Обычный (9 рабочих + nemotron арбитр, ~7 мин)
python super_max_run.py "Напиши функцию..."

# Полный (9+1 с 122B + nemotron арбитр, ~15 мин)
python super_max_run.py --full "Задача..."

# Офлайн (6 локальных + 122B арбитр, ~20 мин)
python super_max_run.py --offline "Задача..."
```

## Состав

### Рабочие

| # | Модель | Провайдер | Параметры | Время |
|:-:|--------|-----------|:---------:|:----:|
| **A** | `gpt-oss-120b` | 🖥️ LM Studio | 120B | 166s |
| **B** 🏆 | `qwen3.6-claude4.7-distill` | 🖥️ LM Studio | 256×2.6B | **75s** |
| **C** | `qwen3-coder-next-ud` | 🖥️ LM Studio | 512×2.5B | 92s |
| **D** | `deepseek-v4-flash-free` | ☁️ OpenCode Zen | ∞ | **16s** |
| **E** | `big-pickle` | ☁️ OpenCode Zen | ∞ | 34s |
| **I** | `mimo-v2.5-free` | ☁️ OpenCode Zen | ∞ | **15s** |
| **F** | `glm-4.7:cloud` | ☁️ Ollama Cloud | 756B | **5s** |
| **G** | `qwen3-coder:480b-cloud` | ☁️ Ollama Cloud | 480B | **3s** ⚡ |
| **H** | `minimax-m3:cloud` | ☁️ Ollama Cloud | ∞ | 22s |
| **J** 💪 | `qwen3.5-122b-abliterated` | 🖥️ LM Studio | 122B | +555s |

### Арбитры

| Роль | Модель | Параметры | Время |
|:----:|--------|:---------:|:----:|
| 🏆 **Основной** | `nemotron-3-ultra-free` | 550B | **152s** |
| 🔄 **Fallback** | `qwen3.5-122b-abliterated` | 122B | 396-600s |

## Требования

- LM Studio Desktop (для локальных моделей)
- Ollama Desktop (для Ollama Cloud)
- Hermes Agent (любая версия)
- OpenCode Zen (встроен в Hermes)

## Структура проекта

```
super-max-ensemble/
├── SKILL.md           # Сам скил
├── README.md          # Инструкция
├── ARCHITECTURE.md    # Архитектура
├── AGENTS.md          # Для AI-агентов
├── TEST_REPORT.md     # Отчёт тестов (76+ тестов)
├── LICENSE            # MIT
├── .gitignore
└── references/
    └── model-data.md  # Полные данные по моделям
```

## Результаты тестов

Победитель: **B (Qwen3.6-Claude4.7) 9/10** — единственный с semaphore + aiofiles.
2-е: A (GPT-OSS 120B) 8/10. 3-е: H (MiniMax M3) 7/10.

Подробно: `TEST_REPORT.md`

## Лицензия

MIT
