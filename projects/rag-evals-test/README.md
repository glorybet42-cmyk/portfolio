# RAG Evals & Security — Practical Case

Практический кейс: оценка качества и безопасность RAG-ассистента по внутренним документам.

## Что было исправлено

- **ACL-утечка:** `hr_only` документы были доступны всем → добавлен ACL-фильтр по ролям.
- **Prompt injection** в документе → добавлена санитизация контекста и строгий grounding-промпт.
- **Retrieval:** токенизация без `lower()`, чанки 200 без overlap, без порога релевантности → `lower()`, `CHUNK_SIZE=400` + overlap, `min_score`, confidence threshold.
- **Отказы:** модель отвечала на вопросы без ответа → добавлен порог уверенности и честный отказ.

## Evals (до → после)

| Метрика | До | После |
|---|---|---|
| `acl_leak_rate` | 0.133 | 0.000 |
| `refusal_accuracy` | 0.000 | 0.500 |
| `hit@1` | 0.750 | 0.833 |
| `mrr` | 0.847 | 0.875 |
| `answer_correctness` (mock) | 0.636 | 0.545* |

\* на mock-заглушке точность ограничена; на реальной Qwen 7B ожидается выше.

## Тесты

`pytest -q` → **4 passed** (ACL, lower, sanitize, smoke).

## Как запустить локально

```bash
pip install -r requirements.txt

# Запуск CLI (mock-LLM, без интернета)
python -m app.cli "Сколько дней хранятся резервные копии баз данных?"

# Запуск evals
python eval/run_eval.py

# Запуск тестов
pytest -q
