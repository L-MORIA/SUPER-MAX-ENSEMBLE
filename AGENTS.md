# SUPER MAX 3×3 Ensemble — AGENTS.md

## Описание для AI-агентов

### Обзор проекта

SUPER MAX 3×3 Coding Ensemble — скил для Hermes Agent, реализующий максимально мощный ансамбль из 9+1 рабочих моделей от 3 провайдеров (LM Studio, Ollama Cloud, OpenCode Zen) с супер-арбитром Nemotron-3 Ultra (550B) и fallback арбитром Qwen3.5-122B-abliterated.

### Ключевые файлы

| Файл | Назначение |
|------|------------|
| `SKILL.md` | Скил для Hermes Agent |
| `README.md` | Инструкция для пользователя |
| `ARCHITECTURE.md` | Архитектура и схема работы |
| `TEST_REPORT.md` | Результаты тестирования (76+ тестов) |
| `AGENTS.md` | Этот файл |
| `references/model-data.md` | Полные данные по всем моделям |

### Технологии

- **Hermes Agent** — фреймворк
- **LM Studio** — локальные модели (7B-120B)
- **Ollama Desktop** v0.30.9 — облачные модели (`:cloud`)
- **OpenCode Zen** — встроенный облачный провайдер
- **Модели:** 19 протестировано, 10 отобрано

### Состав

**Рабочие (9+1):**
- 3 LM Studio: GPT-OSS 120B, Qwen3.6-Claude4.7, Qwen3-Coder-Next, +опц. 122B
- 3 Ollama Cloud: GLM 4.7 756B, Qwen3-Coder 480B, MiniMax M3
- 3 OpenCode Zen: DeepSeek V4 Flash, Big Pickle, Mimo V2.5

**Арбитры:**
- Основной: Nemotron-3 Ultra (550B, OpenCode Zen, ~150s)
- Fallback: Qwen3.5-122B-abliterated (122B, локально, ~600s)

### Тестирование

76+ тестов за 2 дня. Победитель: Qwen3.6-Claude4.7 (9/10).
Полный отчёт: TEST_REPORT.md
