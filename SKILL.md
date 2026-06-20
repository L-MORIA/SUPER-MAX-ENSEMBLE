1|---
2|name: super-max-coding-ensemble
3|description: "SUPER MAX Coding Ensemble — 9+1 рабочих (3 LM Studio + 3 OpenCode Zen + 3 Ollama Cloud + 122B опционально) + супер-арбитр nemotron-3-ultra-free (550B) + fallback арбитр qwen3.5-122b-abliterated. Цикл ~7 мин (без 122B) / ~15 мин (с 122B)."
4|version: 2.0.0
5|author: Hermes Agent
6|license: MIT
7|platforms: [windows, linux, macos]
8|prerequisites:
9|  commands: [python, lms]
10|---
11|
12|# SUPER MAX Coding Ensemble
13|
14|Максимально мощный ансамбль: **3 провайдера × 3 модели + 10-й опционально + 2 арбитра**.
15|
16|## Состав
17|
18|### Рабочие (9+1)
19|
20|| # | Модель | Провайдер | Параметры | Время | Примечание |
21||:-:|--------|-----------|:---------:|:----:|-----------|
22|| **A** | `openai/gpt-oss-120b` | 🖥️ LM Studio | **120B** | 166s | Победитель MAX 9.5/10 |
23|| **B** | `qwen3.6-claude4.7-distill` | 🖥️ LM Studio | 256×2.6B | 75s | 🏆 WINNER (9/10) |
24|| **C** | `qwen3-coder-next-ud` | 🖥️ LM Studio | 512×2.5B | 92s | Быстрый, 0 reasoning |
25|| **D** | `deepseek-v4-flash-free` | ☁️ OpenCode Zen | ∞ | **16s** | Default Hermes |
26|| **E** | `big-pickle` | ☁️ OpenCode Zen | ∞ | 34s | Архитектор |
27|| **I** | `mimo-v2.5-free` | ☁️ OpenCode Zen | ∞ | **15s** | Чистый код |
28|| **F** | `glm-4.7:cloud` | ☁️ Ollama Cloud | **756B** | **5s** | Быстрейший cloud |
29|| **G** | `qwen3-coder:480b-cloud` | ☁️ Ollama Cloud | **480B** | **3s** ⚡ | Fast coding |
30|| **H** | `minimax-m3:cloud` | ☁️ Ollama Cloud | ∞ | 22s | Детальный |
31|| **J** 💪 | `qwen3.5-122b-abliterated` | 🖥️ LM Studio | **122B** | 555s | **Опционально**, только для сложных задач |
32|
33|### Арбитры
34|
35|| Роль | Модель | Параметры | Время |
36||:----:|--------|:---------:|:----:|
37|| 🏆 **Основной** | `opencode/nemotron-3-ultra-free` | **550B** | **152s** |
38|| 🔄 **Fallback** | `qwen3.5-122b-abliterated` | **122B** | 396-600s (max_tokens=6000, timeout=1200s) |
39|
40|Fallback-арбитр включается автоматически если nemotron-3-ultra-free недоступен (нет интернета, 429, timeout).
41|
42|## Время цикла
43|
44|| Режим | Рабочие | Арбитр | Всего |
45||:------|:------:|:------:|:----:|
46|| ⚡ Быстрый | 9 (без J) | nemotron | **~7 мин** |
47|| 🏆 Полный | 9+1 (с J) | nemotron | **~15 мин** |
48|| 🔌 Offline | 9 (без J,D,E,I) | 122B | **~20 мин** |
49|
50|## Скрипт
51|
52|См. `scripts/super_max_run.py`. Режимы:
53|- `python super_max_run.py "ЗАДАЧА"` — 9 рабочих + nemotron арбитр
54|- `python super_max_run.py --full "ЗАДАЧА"` — 9+1 рабочих + nemotron арбитр
55|- `python super_max_run.py --offline "ЗАДАЧА"` — 6 локальных + 122B арбитр
56|
57|## Известные проблемы
58|
59|**Channel Error на 122B:** модель не сломана. Ошибка возникает при HTTP keep-alive timeout
60|(запрос >600s). Решение: timeout=1200s, retry при ошибке, `lms unload --all && lms load ...` если повторяется.
61|