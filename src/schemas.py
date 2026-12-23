"""Contrats partagés entre modules (Pydantic).

ATTENTION : fichier partagé. Le schéma JSON (schema_version 1.0) doit être figé par les trois
membres avant le développement ; toute modification passe par l'équipe (voir CLAUDE.md §4 et §10).

Les classes ci-dessous ne sont que des emplacements : leurs champs restent à définir ensemble.
Identifiant global d'une colonne : "<table_id>:<id_local>" (ex. "T1:c1").
"""

from pydantic import BaseModel

SCHEMA_VERSION = "1.0"


class RawTable(BaseModel):
    """Table CSV brute + métadonnées. TODO : champs à figer en équipe."""


class ProfiledTable(BaseModel):
    """Table profilée (sortie de profile_table). TODO : champs à figer en équipe."""


class CandidateSet(BaseModel):
    """Trois listes (types, relations, abstentions) + preuves + provenance. TODO."""


class KBIndex(BaseModel):
    """Index local : entity_index, type_index, relation_index. TODO."""


class LLMContext(BaseModel):
    """Entrée préparée pour le LLM (sortie de build_context). TODO."""


class AnnotationDocument(BaseModel):
    """Document JSON commun (schema_version 1.0). TODO : champs à figer en équipe."""


class MetricsReport(BaseModel):
    """Rapport d'évaluation TA/CTA/CPA. TODO."""
