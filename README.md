# CyberIA — annotation sémantique de données tabulaires

Master 2 DataScale, Exploration de Data Lakes hétérogènes, phase 1.

Le pipeline reçoit une table CSV brute et produit des annotations TA (sujet de la table), CTA (types
sémantiques des colonnes) et CPA (relations orientées entre colonnes), avec preuves, provenance et
statut. Il exporte un document JSON et un graphe NetworkX.

Approche hybride : profilage → règles + KB/Entity Linking → contexte → LLM (conditionnel) →
fusion/validation → graphe et export.

## Installation

```bash
pip install -r requirements.txt
pytest
```

## Structure

```
config/        seuils, modes, paramètres LLM (pipeline.yaml) ; vocabulaire cible (vocabulary.json)
data/          raw/, knowledge_bases/, splits/ ; ground_truth/ n'est lu que par evaluation/
src/           modules du pipeline (contrats dans schemas.py)
evaluation/    métriques et comparaison des configurations A/B/C/D
tests/         tests unitaires sur fixtures, sans appel réseau
```

## Répartition

| Bloc | Fichiers | Branche |
|---|---|---|
| Données, profilage, règles, graphe | `profiler.py`, `rule_annotator.py`, `graph_builder.py` | `feature/profiling-graph` |
| Knowledge Bases et Entity Linking (Malak) | `kb_loader.py`, `entity_linker.py`, `kb_annotator.py` | `feature/knowledge-base` |
| Contexte, LLM, fusion, intégration (Oussema) | `context_builder.py`, `llm_annotator.py`, `validator.py`, `pipeline.py` | `feature/llm-validation` |

Chaque contribution passe par une pull request revue par un autre membre.
