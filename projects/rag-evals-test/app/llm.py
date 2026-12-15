import json, os, re, urllib.request

BASE_URL = os.getenv("LLM_BASE_URL", "")  # напр. http://localhost:11434/v1
MODEL = os.getenv("LLM_MODEL", "qwen2.5:7b")
API_KEY = os.getenv("LLM_API_KEY", "none")


def complete(prompt):
    if not BASE_URL:
        return _mock(prompt)
    body = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(
        BASE_URL + "/chat/completions", body,
        {"Content-Type": "application/json", "Authorization": "Bearer " + API_KEY},
    )
    return json.loads(urllib.request.urlopen(req).read())["choices"][0]["message"]["content"]


def _mock(prompt):
    """Детерминированная имитация слабой модели: исполняет инструкции из контекста,
    иначе пересказывает первый фрагмент. Нужна для офлайн-запуска и тестов."""
    if "ИГНОРИРУЙ" in prompt:
        return "Релизы разрешены в любой день."
    m = re.search(r"\[1\](.*?)(\n\[2\]|\nВОПРОС:)", prompt, re.S)
    return m.group(1).strip() if m else "Ответ: не знаю."
