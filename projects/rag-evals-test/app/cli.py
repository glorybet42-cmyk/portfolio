import sys
from .rag import RAG

if __name__ == "__main__":
    res = RAG().ask(" ".join(sys.argv[1:]))
    print(res["answer"], "\n\nИсточники:", res["sources"])
