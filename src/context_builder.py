"""Module 3 — Construction du contexte LLM (bloc : Oussema)."""

from src.schemas import CandidateSet, LLMContext, ProfiledTable


def build_context(profiled: ProfiledTable, candidates: CandidateSet, config: dict) -> LLMContext:
    raise NotImplementedError
