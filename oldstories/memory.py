"""Deterministic retrieval prototype. No AI-generated impersonation."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Memory:
    source: str
    story: str

def retrieve(query: str, memories: list[Memory], limit: int = 3) -> list[Memory]:
    terms = set(re.findall(r"[a-z0-9]+", query.lower()))
    if not terms or limit <= 0:
        return []
    ranked = []
    for memory in memories:
        overlap = len(terms & set(re.findall(r"[a-z0-9]+", memory.story.lower())))
        if overlap:
            ranked.append((overlap, memory))
    ranked.sort(key=lambda item: -item[0])
    return [memory for _, memory in ranked[:limit]]
