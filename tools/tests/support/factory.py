"""Builds valid data of an invented dialect. A test changes only what it is about."""
from app.domain.dialect import Dialect
from app.domain.entry import Entry
from app.domain.kinds import Kind
from app.resolution.resolver import ResolvedEntry


def meta(**changes):
    return {"id": "dialect-one", "name": "Example dialect", "description": "Made up.",
            "backgrounds": ["xx", "yy"], "status": "draft", **changes}


def word(id="snek", **changes):
    return {"id": id, "text": {"xx": "snek", "yy": "snik"}, "meaning": "Intensifier.",
            "examples": {"xx": ["Snek yes!", "Snek no!"], "yy": ["Snik yes!"]},
            "origin": "slang", "vulgarity": 0, "humor": 0, "priority": 1, "tags": ["particle"], **changes}


def rule(id="tone", **changes):
    return {"id": id, "title": "Tone", "meaning": "Speech is lively.",
            "humor": 0, "priority": 1, "tags": ["core"], **changes}


def concept(id="trade", **changes):
    return {"id": id, "title": "Trade", "meaning": "Bargaining shapes speech.",
            "humor": 0, "priority": 1, "tags": ["trade"], **changes}


def documents(meta_document=None, rules=None, concepts=None, phrases=None, words=None):
    return {"meta": meta_document or meta(),
            "rules": [rule()] if rules is None else rules,
            "concepts": [concept()] if concepts is None else concepts,
            "phrases": [word("snek-really")] if phrases is None else phrases,
            "words": [word()] if words is None else words}


def dialect(**parts):
    docs = documents(**parts)
    return Dialect.from_documents(docs["meta"], {kind: docs[kind.value] for kind in Kind})


def entry(kind=Kind.WORDS, **data):
    return Entry(kind, data)


def resolved(id, kind=Kind.WORDS, priority=1, core=False, **data):
    return ResolvedEntry(kind, id, priority, data or {"text": id, "meaning": "Meaning."}, core)
