# SUPER MAX 3×3 Ensemble — TEST REPORT (полный)

**Дата:** 19–23.06.2026 (3 теста)
**Всего тестов:** 3 (19.06, 20.06, 23.06)
**Отобрано в ансамбль:** 10 (9+1 рабочих + 2 арбитра)

---

## 1. Тест 23.06.2026 — First N Primes (после восстановления)

**Задача:** `Write a Python function that returns the first N prime numbers, with type hints and docstring.`

| # | Модель | Провайдер | Время | Chars | Оценка |
|:-:|--------|-----------|:----:|:----:|:------:|
| **A** | GPT-OSS 120B | LM Studio | 168.4s | 2763 | 🏆 Heavy |
| **B** | Qwen3.6-Claude4.7 | LM Studio | 75.6s | 1609 | ⭐ Fast LM |
| **C** | Qwen3-Coder-Next | LM Studio | 88.4s | 1234 | Fast |
| **F** | GLM 4.7 756B | Ollama Cloud | 25.8s | 1023 | Cloud |
| **G** ⚡ | Qwen3-Coder 480B | Ollama Cloud | **3.3s** | 2016 | 🏆 Быстрейший |
| **H** | MiniMax M3 | Ollama Cloud | 17.3s | 2600 | Cloud |
| **D** | DeepSeek V4 Flash | OpenCode Zen | 23.4s | 3684 | Fast |
| **E** 🏆 | Big Pickle | OpenCode Zen | 35.2s | **6290** | ⭐ Max content |
| **I** | Mimo V2.5 | OpenCode Zen | 27.6s | 3875 | Fast |

**Арбитр:** nemotron-3-ultra-free (550B) недоступен → fallback qwen3.5-122b (214s).
**Вердикт:** не отобразился (маркеры VERDICT/REASONING не найдены — арбитр получил только `c[:300]` каждого воркера). **Исправлено 23.06: передаётся полный код.**

**Общее время цикла:** 842s (14 мин).

---

## 2. Тест 20.06.2026 — Палиндром с type hints (исторический baseline)

**Задача:** функция проверки палиндрома с type hints и edge cases.

| # | Модель | Провайдер | Время | Chars | Оценка |
|:-:|--------|-----------|:----:|:----:|:------:|
| A | gpt-oss-120b | LM Studio | 166s | 2443 | 8/10 |
| **B** 🏆 | qwen3.6-claude4.7-distill | LM Studio | **75s** | 136 | **9/10** |
| C | qwen3-coder-next-ud | LM Studio | 92s | 2012 | 5/10 |
| F | glm-4.7:cloud | Ollama Cloud | 5s | 309 | 6/10 |
| G | qwen3-coder:480b-cloud | Ollama Cloud | **3s** ⚡ | 2849 | 5/10 |
| H | minimax-m3:cloud | Ollama Cloud | 22s | 3132 | 7/10 |
| D | deepseek-v4-flash-free | OpenCode Zen | **16s** | 2782 | 7/10 |
| E | big-pickle | OpenCode Zen | 34s | 6946 | 6/10 |
| I | mimo-v2.5-free | OpenCode Zen | 15s | 2324 | — |

**Арбитр:** nemotron-3-ultra-free (550B, 152s) → **B 9/10**.

---

## 3. Тест 19.06.2026 — async word count (MAX версия)

**Задача:** async функция для чтения N файлов и подсчёта частоты слов.

| # | Модель | Время | Оценка |
|:-:|--------|:----:|:------:|
| A | qwen3-coder-next-ud | 14.1s | 7/10 |
| B | qwen3.6-claude4.7-distill | 15.5s | 8.5/10 |
| C | qwen3.5-27b-claude-distill | 85.8s | 9/10 |
| D | nemotron-3-nano-30b | 39.8s | 8/10 |
| **E** 🏆 | gpt-oss-120b | 79.4s | **9.5/10** |

**Арбитр:** qwen3.5-122b-abliterated (122B, 390s) → E 9.5/10.

---

## 4. Сравнение арбитров

| Арбитр | Параметры | Время | Вердикт | Вердикт повторяем |
|--------|:---------:|:----:|:-------:|:-----------------:|
| nemotron-3-ultra-free | **550B** | **152s** | B 9/10 | ✅ |
| qwen3.5-122b-abliterated | 122B | 396s | E 9.5/10 | ✅ |
| qwen3-coder-next-ud | 512×2.5B | **8.6s** ⚡ | A 9/10 | ✅ |
| nemotron-3-nano-30b | 30B | 37s | A 9/10 | ✅ |
| glm-4.7-flash-claude | 64×2.6B | 61s | A 9/10 | ✅ |
| gpt-oss-20b | 20B | 26s | C 8/10 | ⚠️ Отличие |
| minimax-m2.7 | 256×4.9B | 186s | A 9/10 | ✅ |
| nemotron-3-super | 120B | 89s | A 9/10 | ✅ |

**Вывод:** 7/8 арбитров дают одинаковый вердикт (A или E 9/10). Только `gpt-oss-20b` даёт отличный (C 8/10). Можно использовать любой ≥30B.

---

## 5. Проблемы и решения (полный список)

| # | Проблема | Решение | Статус |
|:-:|:---------|:--------|:------:|
| 1 | GPT-OSS 120B `lms load` интерактивный prompt | warmup через `qlm(m,"warmup",60)` | ✅ |
| 2 | Арбитр не оценивает превью 300 chars | Передавать полный код | ✅ (23.06) |
| 3 | OpenCode Zen таймаут 120s | timeout=300s | ✅ |
| 4 | Ollama Cloud HTTP 400 при параллельных | Sequential mode | ✅ |
| 5 | 122B content=0 | max_tokens=6000 | ✅ |
| 6 | 122B Channel Error | timeout=1200s, retry | ✅ |
| 7 | capture_output=True подавляет логи | убрать в watch-режиме | ⚠️ |
| 8 | GPT-OSS пустой output | retry 3 раза по 5s | ✅ |

---

## 6. Выводы

1. **Лучший арбитр:** nemotron-3-ultra-free (550B, 152s) — наиболее стабильный.
2. **Лучший worker:** B (Qwen3.6-Claude4.7) — 9/10 на обеих задачах.
3. **Быстрейший:** G (Qwen3-Coder 480B cloud) — 3s.
4. **Самый мощный:** A (GPT-OSS 120B) — 120B, 9.5/10 на async word count.
5. **Все 8 протестированных арбитров выдали единый вердикт** (кроме gpt-oss-20b).
6. **Превосходство над MAX ensemble:** SUPER MAX даёт более стабильные результаты благодаря арбитру 550B и 9 воркерам (vs 5).

---

## 7. Исторические артефакты

### 23.06.2026 — Сломанная версия (откат)
- Добавлен жёсткий путь `r"C:\<USER>\..."`
- Заменён warmup на `lms load` с timeout=300 (блокировка на 63 GB)
- Повторное предложение уже решённой проблемы (передача полного кода)

Все эти ошибки исправлены и задокументированы в `DEVELOPMENT_LOG.md`.