"""Load troubleshooting notes and find the ones that match a user's error."""
from dataclasses import dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent / "knowledge"


@dataclass
class Note:
    title: str
    tags: str
    source: str
    body: str
    path: str


def parse_note(path: Path) -> Note:
    """Read a markdown note with a simple front matter block."""
    text = path.read_text(encoding="utf-8")
    meta = {}
    body = text
    if text.startswith("---"):
        _, header, body = text.split("---", 2)
        for line in header.strip().splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return Note(
        title=meta.get("title", path.stem),
        tags=meta.get("tags", ""),
        source=meta.get("source", ""),
        body=body.strip(),
        path=path.name,
    )


class KnowledgeBase:
    """TF-IDF search over the notes. Simple, fast and needs no model download."""

    def __init__(self, folder: Path = KNOWLEDGE_DIR):
        self.notes = [parse_note(p) for p in sorted(folder.glob("*.md"))]
        if not self.notes:
            raise ValueError(f"No notes found in {folder}")
        docs = [f"{n.title} {n.tags} {n.body}" for n in self.notes]
        # Word pairs help match log phrases such as "exec format" or "memory cgroup".
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(docs)

    def search(self, query: str, k: int = 3, min_score: float = 0.05):
        """Return up to k (note, score) pairs, best first."""
        if not query.strip():
            return []
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        ranked = sorted(zip(self.notes, scores), key=lambda x: x[1], reverse=True)
        return [(n, float(s)) for n, s in ranked[:k] if s >= min_score]
