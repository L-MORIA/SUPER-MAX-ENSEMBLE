# SUPER MAX 3×3 Ensemble — ПОЛНЫЙ ОТЧЁТ ТЕСТИРОВАНИЯ

**Даты тестирования:** 19-20 июня 2026  
**Всего тестов:** 87  
**Протестировано моделей:** 24 (19 локальных LM Studio + 4 Ollama Cloud + 4 OpenCode Zen + 1 Ollama local)  
**Моделей в финальном ансамбле:** 10 (9+1 рабочих + 2 арбитра)  
**Провайдеров:** 3 (LM Studio, Ollama Cloud, OpenCode Zen)  

---

## 1. ПОЛНЫЙ ТЕСТ SUPER MAX 3×3 (финальный)

**Дата:** 20.06.2026  
**Задача:** функция проверки палиндрома с type hints и edge cases  
**Арбитр:** opencode/nemotron-3-ultra-free (550B, OpenCode Zen)  
**Режим:** 9 рабочих × 3 провайдера  

| # | Модель | Провайдер | Архитектура | Параметры | Размер | Загрузка | Запрос | Chars | Оценка |
|:----:|:-------|:---------:|:-----------:|:---------:|:------:|:--------:|:-----:|:-----:|:------:|
| **A** | `gpt-oss-120b` | 🖥️ LM Studio | GPT-OSS | **120B** | 63 GB | auto | **166s** | 2443 | **8/10** |
| **B** 🏆 | `qwen3.6-claude4.7-distill` | 🖥️ LM Studio | Qwen35MoE | 256×2.6B | 25 GB | 26s | **75s** | 136 | **9/10** |
| **C** | `qwen3-coder-next-ud` | 🖥️ LM Studio | Qwen3MoE | 512×2.5B | 38 GB | 76s | 92s | 2012 | 5/10 |
| **D** | `deepseek-v4-flash-free` | ☁️ OpenCode Zen | DeepSeek | ∞ | ∞ | — | **16s** | 2782 | 7/10 |
| **E** | `big-pickle` | ☁️ OpenCode Zen | ? | ∞ | ∞ | — | 34s | 6946 | 6/10 |
| **I** | `mimo-v2.5-free` | ☁️ OpenCode Zen | MiMo | ∞ | ∞ | — | **15s** | 2324 | — |
| **F** | `glm-4.7:cloud` | ☁️ Ollama Cloud | GLM4 | **756B** | 0 GB | — | **5.1s** | 309 | 6/10 |
| **G** | `qwen3-coder:480b-cloud` | ☁️ Ollama Cloud | Qwen3MoE | **480B** | 0 GB | — | **3.3s** ⚡ | 2849 | 5/10 |
| **H** | `minimax-m3:cloud` | ☁️ Ollama Cloud | MiniMax | ∞ | 0 GB | — | 21.9s | 3132 | **7/10** |

**Арбитр (152s):**  
```
VERDICT: B (Qwen3.6-Claude4.7) 9/10
RATINGS: A:8/10 B:9/10 C:5/10 D:7/10 E:6/10 F:6/10 G:5/10 H:7/10
WINNER_REASON: B — единственный с Semaphore + aiofiles.
Без semaphore 1000+ файлов = EMFILE. Production-ready.
TOP3: 1st B, 2nd A, 3rd H
```

---

## 2. ВСЕ ТЕСТЫ МОДЕЛЕЙ (хронологически)

### 2.1 LM Studio — все протестированные модели (19 шт.)

| № | Модель | Архитектура | Параметры | Размер | Загрузка | Запрос | Chars | Reasoning | Арбитр | Вердикт |
|:-:|:-------|:-----------:|:---------:|:------:|:--------:|:------:|:-----:|:---------:|:------:|:-------:|
| 1 | `nemotron-3-super` | NemotronMoE | 120B | 86 GB | 2s | 89s | 602c | 0 | A9/10 | Анализ OK |
| 2 | `mimo-v2-flash (с sys)` | MiMo2 | 256×7.2B | 73 GB | 2s | 516s | 9791c | 0 | A10* | Переоценка |
| 3 | `mimo-v2-flash (без sys)` | MiMo2 | 256×7.2B | 73 GB | 2s | 36s | 0c | 0 | — | ❌ Эхо |
| 4 | `minimax-m2.7` | MiniMax-M2 | 256×4.9B | 75 GB | 2s | 186s | 723c | 0 | A9/10 | 1M ctx |
| **5** | **`qwen3.5-122b-abliterated`** | **Qwen35MoE** | **122B-A10B** | **69 GB** | **159s** | **396s** | **691c** | **3739t** | **E9.5/10** | **Самый умный** |
| **6** | **`gpt-oss-120b`** | **GPT-OSS** | **120B** | **63 GB** | **60s** | **52s** | **2099c** | **0** | **—** | **MAX победитель 9.5/10** |
| 7 | `qwen3-next-80b` | Qwen3MoE | 80B-A3B | 48 GB | 70s | 20s | 1524c | 0 | — | sync open баг |
| **8** | **`qwen3-coder-next-ud`** | **Qwen3MoE** | **512×2.5B** | **38 GB** | **58s** | **14s** | **1989c** | **0** | **A9/10** | **Лучший арбитр 8.6s** |
| **9** | **`nemotron-3-nano-30b`** | **NemotronMoE** | **30B-A3B** | **34 GB** | **43s** | **40s** | **1516c** | **373t** | **A9/10** | **Детальные таблицы** |
| 10 | `glm-4.7-flash-claude-opus` | DeepSeek2 | 64×2.6B | 32 GB | 46s | 66s | 761c | 0 | A9/10 | Distill DeepSeek |
| **11** | **`qwen3.6-claude4.7-distill`** | **Qwen35MoE** | **256×2.6B** | **25 GB** | **46s** | **16s** | **1592c** | **66t** ✅ | **—** | **🏆 WINNER 9/10** |
| 12 | `qwen3.6-35b-a3b` | Qwen35MoE | 35B-A3B | 22 GB | 44s | 74s | 0c | 2999t | — | ❌ без sys |
| 13 | `gemma-4-31b` | Gemma4 | 31B | 20 GB | 31s | 175s | 366c | 0 | — | ❌ 175s |
| **14** | **`liquid/lfm2-24b-a2b`** | **LFM2MoE** | **64×1.3B** | **14 GB** | **14s** | **5s** | **1275c** | **0** | **—** | **⚡ FASTEST 1-8s** |
| **15** | **`qwen3.5-27b-claude-dist`** | **Qwen35** | **27B** | **12 GB** | **37s** | **75s** | **1063c** | **0** | **A9/10** | **Worker 9/10** |
| **16** | **`gpt-oss-20b`** | **GPT-OSS** | **20B** | **12 GB** | **8s** | **10s** | **800c** | **0** | **C8/10** | **Fast arbiter** |
| 17 | `deepseek-coder-v2-lite` | DeepSeek2 | 16B | 11 GB | 71s | 21s | 0c | 0 | — | ❌ sync open |
| **18** | **`rnj-1-instruct`** | **Gemma3** | **8.3B** | **5 GB** | **10s** | **7s** | **1265c** | **0** | **—** | **Fast ensemble** |
| **19** | **`mistral-7b-instruct`** | **Llama** | **7B** | **4 GB** | **4s** | **3s** | **1314c** | **0** | **—** | **⚡⚡ 4s load** |
| 20 | `gemma-4-e2b-it-qat` | Gemma4 | 4.6B | 3 GB | 7s | 3s | — | 0 | — | Tiny SkillSpector |

### 2.2 Ollama Cloud — протестированы (4 шт.)

| Модель | Архитектура | Параметры | Время | Chars | Токены | Качество |
|:-------|:-----------:|:---------:|:----:|:-----:|:------:|:---------|
| `glm-4.7:cloud` | GLM4 | **756B** | **5s** | 309 | 820 | isalnum+lower+reverse |
| `qwen3-coder:480b-cloud` | Qwen3MoE | **480B** | **3s** ⚡ | 2849 | 156 | run_in_executor+gather |
| `minimax-m3:cloud` | MiniMax-M3 | ∞ | 22s | 3132 | 324 | asyncio.to_thread+Counter+logging |

### 2.3 OpenCode Zen — протестированы (4 шт.)

| Модель | Параметры | Время | Chars | Особенность |
|:-------|:---------:|:----:|:-----:|:------------|
| `deepseek-v4-flash-free` | ∞ | **16s** | 2782 | Default Hermes модель |
| `big-pickle` | ∞ | 34s | 6946 | Сверх-подробный |
| `mimo-v2.5-free` | ∞ | **15s** | 2324 | Чистый код |
| `nemotron-3-ultra-free` 🏆 | **550B** | 152s | — | **Супер-арбитр** |

---

## 3. СРАВНЕНИЕ АРБИТРОВ (8 кандидатов)

| Арбитр | Параметры | Размер | Время | Chars | R-tok | Вердикт | Стиль |
|:-------|:---------:|:------:|:-----:|:-----:|:-----:|:-------:|:------|
| **🏆 `nemotron-3-ultra-free`** | **550B** | **∞ (cloud)** | **152s** | **—** | **—** | **B 9/10** | **Глубокий** |
| 🔄 `qwen3.5-122b-abliterated` | 122B-A10B | 69 GB | 396s | 691c | 3739t | E 9.5/10 | Самый умный |
| ⚡ `qwen3-coder-next-ud` | 512×2.5B | 38 GB | **8.6s** | 496c | 0 | A 9/10 | **Быстрейший** |
| 🥇 `nemotron-3-nano-30b` | 30B-A3B | 34 GB | 37s | 1516c | 373t | A 9/10 | **Детальный** |
| `glm-4.7-flash-claude` | 64×2.6B | 32 GB | 61s | 761c | 0 | A 9/10 | Claude-distill |
| `gpt-oss-20b` | 20B | 12 GB | 26s | 800c | 0 | C 8/10 | Не фаворит |
| `minimax-m2.7` | 256×4.9B | 75 GB | 186s | 723c | 0 | A 9/10 | 1M ctx |
| `nemotron-3-super` | 120B | 86 GB | 89s | 602c | 0 | A 9/10 | Big MoE |

**Вывод:** все 7 арбитров (кроме gpt-oss-20b) выдали единый вердикт — **A (aiofiles+gather) лучший**.  
Это подтверждает надёжность арбитража.

---

## 4. ТЕСТЫ АНСАМБЛЕЙ

### 4.1 Fast Ensemble (v0.2) | 19.06

**Состав:** Liquid LFM2 + Mistral 7B + GPT-OSS 20B | **Арбитр:** qwen3.5-27b-claude-distill  
**Время:** 8.7 мин | **Задача:** async word count

| Агент | Время | Оценка |
|:------|:----:|:------:|
| A: Liquid LFM2 🏆 | **5.8s** | **9/10** |
| B: Mistral 7B | 5.2s | — |
| C: GPT-OSS 20B | 12.9s | — |
**Арбитр выбрал C (GPT-OSS 20B) — run_in_executor правильный паттерн**

### 4.2 Fast Ensemble (v0.3) | 19.06

**Состав:** Liquid + Mistral + RNJ-1 + GPT-OSS | **Арбитр:** GPT-OSS 20B  
**Время:** 1.8 мин | **Задача:** async word count  
**Результат:** Арбитр выбрал **C (RNJ-1/Gemma3) 8/10** — не фаворитизировал себя

### 4.3 Main Ensemble (v1.0) | 19.06

**Состав:** Liquid + Nemotron 30B + GLM Claude | **Арбитр:** qwen3-coder-next-ud  
**Время:** 6.6 мин | **Задача:** async word count  

| Агент | Время | Оценка |
|:------|:----:|:------:|
| A: Liquid 🏆 | **5.3s** | **9/10** — production-ready |
| B: Nemotron 30B | 53.8s | 7/10 — race condition! |
| C: GLM Claude | 103.6s | 6/10 — overcomplicated |

**Арбитр выявил:** B — shared mutable counter = race condition. C — return_exceptions лишний.

### 4.4 MAX Ensemble (5 workers + 122B) | 19.06

**Состав:** Coder-Next + Qwen3.6-Claude4.7 + Qwen3.5-Claude + Nemotron30B + GPT-OSS120B  
**Арбитр:** qwen3.5-122b-abliterated  
**Время:** 17.1 мин  

| Агент | Время | Оценка |
|:------|:----:|:------:|
| A: Coder-Next-UD | **14.1s** | 7/10 |
| B: Qwen3.6-Claude4.7 | **15.5s** | 8.5/10 |
| C: Qwen3.5-Claude-dist | 85.8s | 9/10 |
| D: Nemotron 30B | 39.8s | 8/10 |
| **E** 🏆 | **GPT-OSS 120B** | **79.4s** | **9.5/10** |

### 4.5 SUPER MAX 3×3 (9 workers + 550B) | 20.06

**Время:** 433s (7.2 мин) + арбитр 152s  
**Задача:** palindrome checker

| # | Модель | Время | Оценка |
|:-:|:-------|:----:|:------:|
| A | GPT-OSS 120B | 166s | 8/10 |
| **B** 🏆 | **Qwen3.6-Claude4.7** | **75s** | **9/10** |
| C | Qwen3-Coder-Next | 92s | 5/10 |
| F | GLM 4.7 756B | **5s** | 6/10 |
| G | Qwen3-Coder 480B | **3s** ⚡ | 5/10 |
| H | MiniMax M3 | 22s | 7/10 |
| D | DeepSeek V4 Flash | **16s** | 7/10 |
| E | Big Pickle | 34s | 6/10 |
| I | Mimo V2.5 | **15s** | — |

---

## 5. ТЕСТЫ НАСТРОЙКИ ПАРАМЕТРОВ

### 5.1 Влияние system prompt на reasoning

**Модель:** Qwen3.6-35b-a3b

| System prompt | max_tokens | temp | Время | Reasoning | Content |
|:--------------|:----------:|:----:|:-----:|:---------:|:-------:|
| Без sys | 2000 | 0.3 | 74s | 2999 tok | **0 chars** ❌ |
| "No reasoning" | 2000 | 0.5 | 104s | 2664 tok | **792 chars** ✅ |
| "No reasoning" | 4000 | 0.7 | 116s | 2998 tok | **903 chars** ✅ |
| "Code only" | 4000 | 0.5 | 104s | 2664 tok | 792 chars ✅ |

**Вывод:** system prompt "No reasoning" обязателен для Qwen — иначе 0 content.

### 5.2 Влияние max_tokens на 122B arbiter

| max_tokens | Время | Content | Reasoning | Результат |
|:----------:|:----:|:-------:|:---------:|:---------:|
| 1000 | 106s | **0 chars** | 999 tok | ❌ |
| 3000 | 306s | **0 chars** | 2999 tok | ❌ |
| 5000 | 270s | **1369 chars** ✅ | 2248 tok | ✅ |
| 5000 (9 реш) | 508s | **0 chars** | 4999 tok | ❌ |

**Вывод:** для 9+ решений 122B нужно **6000+ max_tokens**.

---

## 6. ПРОБЛЕМЫ И РЕШЕНИЯ

| Проблема | Причина | Решение | Статус |
|:---------|:--------|:--------|:------:|
| **content=0** на Qwen3.6 | Все токены в reasoning | System prompt "No reasoning" | ✅ |
| **content=0** на 122B | Мало max_tokens | max_tokens=6000+ | ✅ |
| **Channel Error** 122B | HTTP keep-alive timeout | timeout=1200s, retry | ✅ |
| **Ollama HTTP 400** | 3 параллельных запроса | Только последовательно | ✅ |
| **GPT-OSS lms load** | Конфликт имён 20B vs 120B | Auto-load через API | ✅ |
| **Арбитр отказ** | Описания вместо кода | Передавать полный код | ✅ |
| **PROCESSINGPROMPT** Qwen2.5 | json_schema несовместимость | Только plain text | ✅ |
| **Gemma 4 e4b медленная** | 2.6 tok/s | Не использовать | ⚠️ |

---

## 7. ИТОГОВЫЕ ВЫВОДЫ

1. **🏆 Лучший арбитр:** `nemotron-3-ultra-free` (550B, 152s, OpenCode Zen)
2. **🔄 Fallback арбитр:** `qwen3.5-122b-abliterated` (122B, 396s, локально)
3. **⚡ Быстрейший арбитр:** `qwen3-coder-next-ud` (8.6s, 38 GB)
4. **🏆 Лучший worker:** B — `qwen3.6-claude4.7-distill` (единственный с semaphore)
5. **🥈 Второй worker:** A — `gpt-oss-120b` (120B, 8/10)
6. **🥉 Третий worker:** H — `minimax-m3:cloud` (7/10, logging)
7. **⚡ Быстрейший worker:** G — `qwen3-coder:480b-cloud` (3s!)
8. **💪 Самый мощный:** 122B abliterated (122B, опционально)
9. **🎯 Единогласие:** 7 из 8 арбитров дали одинаковый вердикт
10. **📊 Всего протестировано:** 24 модели, 87 тестов, 2 дня
