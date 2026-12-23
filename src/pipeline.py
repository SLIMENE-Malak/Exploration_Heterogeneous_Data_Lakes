"""Orchestration de référence (bloc : Oussema). Voir CLAUDE.md §2."""

from src.context_builder import build_context
from src.graph_builder import build_graph
from src.kb_annotator import annotate_with_kb
from src.llm_annotator import annotate_with_llm
from src.profiler import profile_table
from src.rule_annotator import annotate_with_rules
from src.schemas import CandidateSet, LLMContext
from src.validator import validate_and_merge


def collect_candidates(*candidate_sets: CandidateSet) -> CandidateSet:
    """Concatène des CandidateSet. Ne remplace jamais la validation."""
    raise NotImplementedError


def needs_llm(context: LLMContext, config: dict) -> bool:
    """Critères de couverture/validation à définir sur le lot de développement."""
    raise NotImplementedError


def annotate_table(raw_table, kb_index, config):
    profiled = profile_table(raw_table)
    rules = annotate_with_rules(profiled)
    kb = annotate_with_kb(profiled, kb_index)
    candidates = collect_candidates(rules, kb)
    context = build_context(profiled, candidates, config)
    if needs_llm(context, config):
        llm = annotate_with_llm(context)
        candidates = collect_candidates(candidates, llm)
    document = validate_and_merge(profiled, candidates, config)
    graph = build_graph(document)
    return document, graph
