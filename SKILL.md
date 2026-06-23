---
name: super-max-coding-ensemble
description: "SUPER MAX Coding Ensemble — 9+1 рабочих (3 LM Studio + 3 OpenCode Zen + 3 Ollama Cloud + 122B опционально) + супер-арбитр nemotron-3-ultra-free (550B) + fallback арбитр qwen3.5-122b-abliterated. Цикл ~7 мин (без 122B) / ~15 мин (с 122B)."
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
prerequisites:
  commands: [python, lms]
---

# SUPER MAX Coding Ensemble

Максимально мощный ансамбль: **3 провайдера × 3 модели + 10-й опционально + 2 арбитра**.

## Состав

### Рабочие (9+1)

| # | Модель | Провайдер | Параметры | Время | Примечание |
|:-:|--------|-----------|:---------:|:----:|-----------|
| **A** | `openai/gpt-oss-120b` | 🖥️ LM Studio | **120B** | 166s | Победитель MAX 9.5/10 |
| **B** | `qwen3.6-claude4.7-distill` | 🖥️ LM Studio | 256×2.6B | 75s | 🏆 WINNER (9/10) |
| **C** | `qwen3-coder-next-ud` | 🖥️ LM Studio | 512×2.5B | 92s | Быстрый, 0 reasoning |
| **D** | `deepseek-v4-flash-free` | ☁️ OpenCode Zen | ∞ | **16s** | Default Hermes |
| **E** | `big-pickle` | ☁️ OpenCode Zen | ∞ | 34s | Архитектор |
| **I** | `mimo-v2.5-free` | ☁️ OpenCode Zen | ∞ | **15s** | Чистый код |
| **F** | `glm-4.7:cloud` | ☁️ Ollama Cloud | **756B** | **5s** | Быстрейший cloud |
| **G** | `qwen3-coder:480b-cloud` | ☁️ Ollama Cloud | **480B** | **3s** ⚡ | Fast coding |
| **H** | `minimax-m3:cloud` | ☁️ Ollama Cloud | ∞ | 22s | Детальный |
| **J** 💪 | `qwen3.5-122b-abliterated` | 🖥️ LM Studio | **122B** | 555s | **Опционально**, только для сложных задач |

### Арбитры

| Роль | Модель | Параметры | Время |
|:----:|--------|:---------:|:----:|
| 🏆 **Основной** | `opencode/nemotron-3-ultra-free` | **550B** | **152s** |
| 🔄 **Fallback** | `qwen3.5-122b-abliterated` | **122B** | 396-600s (max_tokens=6000, timeout=1200s) |

Fallback-арбитр включается автоматически если nemotron-3-ultra-free недоступен (нет интернета, 429, timeout).

## Время цикла

| Режим | Рабочие | Арбитр | Всего |
|:------|:------:|:------:|:----:|
| ⚡ Быстрый | 9 (без J) | nemotron | **~7 мин** |
| 🏆 Полный | 9+1 (с J) | nemotron | **~15 мин** |
| 🔌 Offline | 9 (без J,D,E,I) | 122B | **~20 мин** |

## Скрипт

См. `scripts/super_max_run.py`. Режимы:
- `python super_max_run.py "ЗАДАЧА"` — 9 рабочих + nemotron арбитр
- `python super_max_run.py --full "ЗАДАЧА"` — 9+1 рабочих + nemotron арбитр
- `python super_max_run.py --offline "ЗАДАЧА"` — 6 локальных + 122B арбитр
- `python super_max_run.py --dry-run "ЗАДАЧА"` — только pre-flight check, без запуска воркеров

Перед запуском воркеров автоматически выполняется **pre-flight check** (скилл `super-max-preflight`). Проверяются только локальные LM‑Studio модели (облачные OpenCode Zen и Ollama Cloud игнорируются — фильтр `p == 'lm'`). Если хотя бы одна LM‑модель не найдена в `lms ls`, скрипт завершается с ошибкой и не запускает дорогой цикл.

## Критическое правило: арбитр получает ПОЛНЫЕ решения воркеров

Арбитр (nemotron-3-ultra-free 550B) должен получать **полный текст** каждого решения, а не краткое превью. Немотрон отказывается оценивать описания — ему нужен реальный код/анализ.

**Правильный формат промпта арбитра:**
```
=== Решение A ===
[ПОЛНЫЙ ТЕКСТ решения A — все символы]
=== Решение B ===
[ПОЛНЫЙ ТЕКСТ решения B — все символы]
...
**VERDICT:** ...
**REASONING:** ...
```

**Неправильный формат (теряет качество арбитража):**
```
Решение A: первые 300 chars из 6242...
```

Проверено 23.06.2026: полный код (6000+ chars) даёт содержательный вердикт; превью 300 chars — поверхностный.

## Известные проблемы

### 1. HTTP 400 на GPT-OSS 120B (auto-load через warmup, НЕ через lms load)

**Симптом:** `qlm()` падает с `HTTPError: HTTP Error 400` при попытке auto-load через API.

**Причина:** Модель `openai/gpt-oss-120b` (63 GB) и `qwen3.5-122b-a10b-abliterated-v1-i1` (69 GB) не подхватываются через `lms load` — конфликт имён с `openai/gpt-oss-120b` (vs 20B) и `qwen3-coder-next-ud` (vs abliterated). `lms load` открывает **интерактивный prompt** и подвисает на неопределённое время. Процесс выглядит зависшим без вывода.

**Правильный фикс — warmup через qlm():**
```python
if l == "A" or l == "J":
    try: qlm(m, "warmup", 60)   # LM Studio сам подгружает модель при первом запросе
    except: pass
else:
    subprocess.run([LMS, "load", m], capture_output=True, timeout=180)
c = qlm(m, TASK)
```

**НЕПРАВИЛЬНЫЙ фикс (НЕ делать):**
```python
# ❌ Это сломает 120B/122B — lms load зависнет в интерактивном prompt
if l == "A" or l == "J":
    subprocess.run([LMS, "load", m], capture_output=True, timeout=300)
    time.sleep(5)
```

Проверено 23.06.2026: warmup через `qlm(m,"warmup",60)` отрабатывает за 160–170s (для 63 GB), `lms load` — зависает неопределённо. Документировано в `references/super-max-restore-23-june-2026.md`.

### 1b. Захардкоженный путь к lms.exe ломает переносимость

**Симптом:** `FileNotFoundError: [WinError 2]` или скрипт не находит `lms`.

**Причина:** Использование `LMS = r"~/.lmstudio/bin/lms.exe"` вместо `os.path.expanduser`.

**Правильный фикс:**
```python
import os
LMS = os.path.join(os.path.expanduser("~"), ".lmstudio", "bin", "lms.exe")
```

Проверено 23.06.2026: при «упрощении» путя до `r"C:\<USER>\..."` скрипт переставал работать на любой машине, кроме исходной.

### 1c. Арбитр не оценивает превью — передавать полный код

**Симптом:** Арбитр (nemotron-3-ultra-free 550B или qwen3.5-122b) возвращает пустой блок или поверхностный вердикт без `VERDICT/RATING/WINNER/REASONING`.

**Причина:** Большие модели требуют полного контекста для семантической оценки. Обрезка `c[:300]` лишает их возможности анализировать.

**Правильный фикс:**
```python
results[l] = (n, p, f"{time.time()-t0:.1f}s", len(c), c)  # ПОЛНЫЙ ТЕКСТ
# НЕ c[:300] — это ломает арбитраж
```

Проверено 23.06.2026: первый тест с `c[:300]` — вердикт отсутствует, второй тест с `c` — WINNER 9.5/10.

### 2. OpenCode Zen таймауты (120s недостаточно)

**Симптом для Worker I (mimo-v2.5-free):** `subprocess.TimeoutExpired` при 120s.
Реальное время инференса: 344s (замер 23.06.2026).

**Фикс:** `timeout = 300` вместо 120 для OpenCode Zen workers.

### 3. capture_output=True подавляет логи

**Симптом:** Скрипт в background → лог пустой. Не видно загрузки моделей.

**Фикс:** Заменить `capture_output=True` на вывод в консоль или файл.

### 4. Channel Error на 122B

Ошибка при HTTP keep-alive timeout (запрос >600s). Решение: timeout=1200s, retry.

### 5. Пустой output у GPT-OSS 120B (0 chars)

**Симптом:** curl возвращает ответ, но content пустой (0 chars). `lms ps` показывает модель загруженной, но API возвращает `choices[0].message.content = ""`.

**Причина:** GPT-OSS 120B может не находиться в VRAM, хотя `lms ps` её показывает. Требуется явный `lms load` и повторная попытка через 5-10s после загрузки.

**Фикс:**
```python
# Добавить проверку content после qlm()
for attempt in range(3):
    content = qlm(model, TASK)
    if len(content) > 0:
        break
    print(f"  Retry {attempt+1} after 5s...")
    time.sleep(5)
```

### 6. Воркеры OpenCode Zen зависают при parallel-запросе

**Симптом:** Threading-запросы к Workers E (big-pickle) и I (mimo-v2.5-free) через Python threading падают с таймаутом.

**Причина:** OpenCode Zen не поддерживает множественные concurrent запросы (rate limit или provider-side throttling).

**Фикс:** Sequential mode для OpenCode Zen воркеров:
```python
# Вместо threading для OpenCode Zen:
for lbl, mdl in [("D", "deepseek-v4-flash-free"), ("E", "big-pickle"), ("I", "mimo-v2.5-free")]:
    run_single(lbl, mdl)  # последовательно
```

## Workflow правила (выучены 23.06.2026)

### R1. Всегда проверять `session_search` перед предложением решения

Этот ансамбль уже был собран, протестирован и запушен в `L-MORIA/SUPER-MAX-ENSEMBLE` 19–20.06.2026. Если возникает проблема — первое действие:

```python
session_search(query="super max ensemble gpt-oss-120b загрузка", limit=3)
session_search(query="arbiter nemotron не оценивает", limit=3)
```

Не изобретать решения заново — искать в прошлых сессиях.

### R2. Сразу сообщать о проблемах при background-процессах

Если фоновый процесс висит без вывода >2 мин, **сразу** сообщить пользователю:
- Что наблюдается (uptime, пустой вывод, состояние `lms ps`)
- Подозрение на причину
- Что собираюсь сделать (kill, ретрай, изменение подхода)

Не молча убивать и не молча ретраить. Это записано в USER.md как обязательное правило.

### R3. Не предлагать «удалить/заменить» рабочий ансамбль

Если пользователь говорит «оно работало раньше» — это сигнал искать исходник и сравнивать, а НЕ предлагать «Вариант 4: убрать GPT-OSS 120B». Текущий состав — результат тестов 19–20.06, менять только по реальной причине.

### R4. Не хардкодить пути `C:\<USER>\...`

```python
# ✅ Правильно:
import os
LMS = os.path.join(os.path.expanduser("~"), ".lmstudio", "bin", "lms.exe")

# ❌ Неправильно:
LMS = r"~/.lmstudio/bin/lms.exe"
```

### R5. Не «улучшать» код, который работает особым способом

Перед правкой существующего кода — прочитать ВСЕ Known Issues в файле. Warmup через `qlm()` для A/J — это не баг, а фикс для конфликта имён. Не заменять на «более очевидный» `lms load`.

## Связанные скиллы

- `super-max-preflight` — pre-flight check для проверки доступности LM‑Studio моделей перед запуском.
- `lmstudio-ensemble` — лёгкий LM-Studio ансамбль (3 модели, ~1.5 мин).
- `max-coding-ensemble` — средний ансамбль (5 моделей, ~7 мин).
- `coding-ensemble` — базовый ансамбль.

## Связанные проекты

- `F:\SUPER-MAX-ENSEMBLE\` — локальный репозиторий с зеркалом на GitHub `L-MORIA/SUPER-MAX-ENSEMBLE`. Полный журнал разработки в `DEVELOPMENT_LOG.md`, тесты в `TEST_REPORT.md`.

## История восстановлений

- `references/super-max-restore-23-june-2026.md` — полный лог отката после сломанных правок 23.06.2026 (warmup→lms load, os.path.expanduser→хардкод, c[:300]→c).
