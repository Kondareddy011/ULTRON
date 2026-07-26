# brain/knowledge_graph.py

from typing import Dict, Any, List

class KnowledgeGraph:
    def __init__(self):
        self.nodes: Dict[str, Dict[str, Any]] = {}
        self.edges: List[Dict[str, str]] = []

    def add_concept(self, name: str, details: Dict[str, Any]):
        self.nodes[name] = details
        print(f"[KnowledgeGraph] Added concept: {name}")

    def add_relation(self, source: str, target: str, relation_type: str):
        self.edges.append({
            "source": source,
            "target": target,
            "relation": relation_type
        })
        print(f"[KnowledgeGraph] Added relation: {source} --({relation_type})--> {target}")

    def get_related(self, name: str) -> List[str]:
        related = []
        for edge in self.edges:
            if edge["source"] == name:
                related.append(edge["target"])
            elif edge["target"] == name:
                related.append(edge["source"])
        return list(set(related))
