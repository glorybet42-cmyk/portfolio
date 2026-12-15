from app.rag import RAG


def test_runs():
    assert "answer" in RAG().ask("Сколько хранятся бэкапы?")
