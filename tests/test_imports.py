"""Vérifie que l'arborescence et les contrats s'importent."""

import importlib

import pytest

MODULES = [
    "src.schemas", "src.profiler", "src.rule_annotator", "src.kb_loader",
    "src.entity_linker", "src.kb_annotator", "src.context_builder",
    "src.llm_annotator", "src.validator", "src.graph_builder", "src.pipeline",
    "evaluation.metrics", "evaluation.benchmark",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)
