"""Module 2B — Entity Linking : exacte → alias → approchée (bloc : Malak)."""

from src.schemas import KBIndex


def link_value(value: str, kb_index: KBIndex) -> list:
    """Retourne zéro, un ou plusieurs candidats ; ne jamais choisir au hasard."""
    raise NotImplementedError
