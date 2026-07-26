# memory/vector_db.py

from typing import List, Dict, Any

class MockVectorDB:
    def __init__(self):
        # Stores embeddings and metadata
        self.vectors: List[Dict[str, Any]] = []

    def insert(self, text: str, metadata: Dict[str, Any]):
        # Simulated embedding insertion
        self.vectors.append({
            "text": text,
            "metadata": metadata
        })
        print(f"[VectorDB] Stored embedding for text: '{text[:50]}...'")

    def similarity_search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        # Simulated search: matches based on basic keyword inclusion
        results = []
        words = query.lower().split()
        for item in self.vectors:
            matches = sum(1 for w in words if w in item["text"].lower())
            if matches > 0:
                results.append((matches, item))
        results.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for score, item in results[:top_k]]
