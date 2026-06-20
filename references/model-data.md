# Model Data — полные результаты всех тестов

## Все протестированные модели

| Модель | Архитектура | Параметры | Размер | Загрузка | Запрос | Chars | R-tok | Арбитр | Источник |
|:-------|:-----------:|:---------:|:------:|:--------:|:------:|:----:|:-----:|:------:|:--------:|
| nemotron-3-super | NemotronMoE | 120B | 86GB | 2s | 89s | 602c | 0 | A9/10 | LM Studio |
| mimo-v2-flash | MiMo2 | 256×7.2B | 73GB | 2s | 516s | 9791c | 0 | A10* | LM Studio |
| minimax-m2.7 | MiniMax-M2 | 256×4.9B | 75GB | 2s | 186s | 723c | 0 | A9/10 | LM Studio |
| **qwen3.5-122b-abliterated** | **Qwen35MoE** | **122B-A10B** | **69GB** | **159s** | **396s** | **691c** | **3739t** | **E9.5/10** | **LM Studio** |
| **gpt-oss-120b** | **GPT-OSS** | **120B** | **63GB** | **60s** | **52s** | **2099c** | **0** | **—** | **LM Studio** |
| qwen3-next-80b | Qwen3MoE | 80B-A3B | 48GB | 70s | 20s | 1524c | 0 | — | LM Studio |
| **qwen3-coder-next-ud** | **Qwen3MoE** | **512×2.5B** | **38GB** | **58s** | **14s** | **1989c** | **0** | **A9/10** | **LM Studio** |
| **nemotron-3-nano-30b** | **NemotronMoE** | **30B-A3B** | **34GB** | **43s** | **40s** | **1516c** | **373t** | **A9/10** | **LM Studio** |
| glm-4.7-flash-claude | DeepSeek2 | 64×2.6B | 32GB | 46s | 66s | 761c | 0 | A9/10 | LM Studio |
| **qwen3.6-claude4.7-dist** | **Qwen35MoE** | **256×2.6B** | **25GB** | **46s** | **16s** | **1592c** | **66t** | **—** | **LM Studio** |
| qwen3.6-35b-a3b | Qwen35MoE | 35B-A3B | 22GB | 44s | 74s | 0c | 2999t | — | LM Studio |
| gemma-4-31b | Gemma4 | 31B | 20GB | 31s | 175s | 366c | 0 | — | LM Studio |
| **liquid/lfm2-24b-a2b** | **LFM2MoE** | **64×1.3B** | **14GB** | **14s** | **5s** | **1275c** | **0** | **—** | **LM Studio** |
| **qwen3.5-27b-claude-dist** | **Qwen35** | **27B** | **12GB** | **37s** | **75s** | **1063c** | **0** | **A9/10** | **LM Studio** |
| **gpt-oss-20b** | **GPT-OSS** | **20B** | **12GB** | **8s** | **10s** | **800c** | **0** | **C8/10** | **LM Studio** |
| deepseek-coder-v2 | DeepSeek2 | 16B | 11GB | 71s | 21s | 0c | 0 | — | LM Studio |
| **rnj-1-instruct** | **Gemma3** | **8.3B** | **5GB** | **10s** | **7s** | **1265c** | **0** | **—** | **LM Studio** |
| **mistral-7b** | **Llama** | **7B** | **4GB** | **4s** | **3s** | **1314c** | **0** | **—** | **LM Studio** |
| gemma-4-e2b-qat | Gemma4 | 4.6B | 3GB | 7s | 3s | 0c | 0 | — | LM Studio |

## Облачные модели

| Модель | Провайдер | Время | Chars | Токены | Тест |
|:-------|:---------:|:----:|:----:|:-----:|:----:|
| glm-4.7:cloud | Ollama Cloud | **5s** | 309 | 820 | ✅ |
| qwen3-coder:480b-cloud | Ollama Cloud | **3s** ⚡ | 2849 | 156 | ✅ |
| minimax-m3:cloud | Ollama Cloud | 22s | 3132 | 324 | ✅ |
| deepseek-v4-flash-free | OpenCode Zen | **16s** | 2782 | — | ✅ |
| big-pickle | OpenCode Zen | 34s | 6946 | — | ✅ |
| mimo-v2.5-free | OpenCode Zen | **15s** | 2324 | — | ✅ |
| nemotron-3-ultra-free | OpenCode Zen | 152s | — | — | ✅ |

## Быстрейшие

| Модель | Время запроса |
|:-------|:------------:|
| ⚡ mistral-7b | 3s |
| ⚡ gemma-4-e2b | 3s |
| ⚡ qwen3-coder:480b-cloud | 3s |
| ⚡ glm-4.7:cloud | 5s |
| ⚡ liquid/lfm2-24b | 5s |
