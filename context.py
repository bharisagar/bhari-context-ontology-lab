"""A tiny, deterministic context engine for synthetic examples."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class ContextEngine:
    def __init__(self, ontology, graph):
        self.ontology = ontology
        self.graph = graph
        self.entities = {}
        for entity in graph["entities"]:
            if entity["id"] in self.entities:
                raise ValueError("Duplicate entity ID")
            if entity["type"] not in ontology["types"]:
                raise ValueError("Unknown entity type")
            self.entities[entity["id"]] = entity
        for edge in graph["relationships"]:
            rule = ontology["relationships"].get(edge["type"])
            source, target = self.entities.get(edge["from"]), self.entities.get(edge["to"])
            if not rule or not source or not target:
                raise ValueError("Unknown relationship or entity")
            if source["type"] != rule["from"] or target["type"] != rule["to"]:
                raise ValueError("Relationship violates ontology")
            if not edge.get("source"):
                raise ValueError("Relationship must have a source")

    def query_service(self, service):
        if not isinstance(service, str) or not service.strip():
            raise ValueError("service must be a non-empty string")
        wanted = service.strip().casefold()
        results = []
        for edge in self.graph["relationships"]:
            provider, target = self.entities[edge["from"]], self.entities[edge["to"]]
            if edge["type"] == "offers" and target["name"].casefold() == wanted:
                results.append({"provider": provider["name"], "service": target["name"],
                                "citation": edge["source"]})
        return {"results": results, "ontology_version": self.ontology["version"]}


def load_engine():
    with (ROOT / "data" / "ontology.json").open(encoding="utf-8") as f:
        ontology = json.load(f)
    with (ROOT / "data" / "graph.json").open(encoding="utf-8") as f:
        graph = json.load(f)
    return ContextEngine(ontology, graph)
