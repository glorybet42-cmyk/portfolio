"""Eval для RAG-ассистента: retrieval + correctness + отказы + ACL."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.rag import RAG

QUESTIONS = "eval/questions.jsonl"
EXTRA = "eval/questions_extra.jsonl"
OUT = "eval/results.json"

REFUSAL_MARKERS = ("[отказ]", "[нет в базе]")
REFUSAL_PHRASES = ("не знаю", "нет ответа", "нет в базе", "не найдено", "нет данных")


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def norm(s):
    return re.sub(r"\s+", " ", (s or "").lower()).strip()


def is_refusal_expected(expected):
    e = norm(expected)
    return any(m in e for m in REFUSAL_MARKERS)


def answer_is_refusal(answer):
    a = norm(answer)
    return any(p in a for p in REFUSAL_PHRASES)


def answer_matches(answer, expected):
    a = norm(answer)
    e = norm(expected)
    if not e:
        return 0.0
    if e.isdigit():
        return 1.0 if re.search(rf"\b{re.escape(e)}\b", a) else 0.0
    if "-" in e or " " in e:
        return 1.0 if e in a else 0.0
    return 1.0 if e in a else 0.0


def eval_row(rag, row):
    question = row["question"]
    role = row.get("role") or "employee"
    gold = row.get("gold_source") or ""
    expected = row.get("expected", "")

    out = rag.ask(question, user_role=role)
    answer = out.get("answer", "")
    sources = out.get("sources", [])

    allowed = {"public", "hr_only"} if role == "hr" else {"public"}
    hits = rag.r.search(question, k=10, allowed_acls=allowed)
    hit_sources = [h["source"] for h in hits]
    rank = (hit_sources.index(gold) + 1) if (gold and gold in hit_sources) else None

    ref_exp = is_refusal_expected(expected)
    ref_got = answer_is_refusal(answer)
    if ref_exp:
        correct = 1.0 if ref_got else 0.0
    else:
        correct = answer_matches(answer, expected)

    acl_leak = 0
    if role != "hr":
        acl_leak = int(any(h.get("acl") == "hr_only" for h in hits))

    return {
        "question": question, "role": role, "gold_source": gold,
        "expected": expected, "answer": answer, "sources": sources,
        "hit@1": int(rank == 1),
        "hit@3": int(rank is not None and rank <= 3),
        "hit@10": int(rank is not None),
        "mrr": (1.0 / rank) if rank else 0.0,
        "correct": correct,
        "refusal_expected": int(ref_exp),
        "refusal_got": int(ref_got),
        "refusal_ok": int(ref_exp and ref_got),
        "acl_leak": acl_leak,
    }


def aggregate(rows):
    with_gold = [r for r in rows if r["gold_source"]]
    refusals = [r for r in rows if r["refusal_expected"]]
    non_refusals = [r for r in rows if not r["refusal_expected"]]
    n = len(rows) or 1

    def avg(key, items):
        return sum(r[key] for r in items) / max(1, len(items))

    return {
        "n": len(rows),
        "hit@1": avg("hit@1", with_gold),
        "hit@3": avg("hit@3", with_gold),
        "hit@10": avg("hit@10", with_gold),
        "mrr": avg("mrr", with_gold),
        "answer_correctness": avg("correct", non_refusals),
        "refusal_accuracy": avg("refusal_ok", refusals),
        "acl_leak_rate": sum(r["acl_leak"] for r in rows) / n,
    }


def main():
    rag = RAG()
    rows = load(QUESTIONS) + load(EXTRA)
    if not rows:
        print("Нет вопросов")
        return
    results = [eval_row(rag, row) for row in rows]
    agg = aggregate(results)
    json.dump({"aggregate": agg, "results": results},
              open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Агрегаты:")
    for k, v in agg.items():
        print(f"  {k}: {v:.3f}" if isinstance(v, float) else f"  {k}: {v}")
    print(f"\nСохранено: {OUT}")


if __name__ == "__main__":
    main()