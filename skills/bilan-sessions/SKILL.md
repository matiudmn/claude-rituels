---
name: bilan-sessions
description: Bilan des sessions Claude Code sur une période (30 jours par défaut). Extrait les faits de chaque session (temps actif, outils, erreurs, refus, interruptions, compactions, skills, modèles, tokens), fait classer par des sous-agents chaque message tapé par l'utilisateur (correction, frustration, relance, cause, règle attendue, cible), puis rend les causes principales et 3 à 7 corrections chiffrées (consigne du CLAUDE.md, skill, hook, outil), appliquées seulement sur son accord. Utiliser quand l'utilisateur dit « bilan des sessions », « analyse nos sessions », « nos erreurs », « ce que nous répétons », « améliore notre façon de travailler », ou lors d'une revue mensuelle.
argument-hint: [jours, 30 par défaut]
---

# Bilan des sessions

But : trouver ce qui coûte du temps ou fait répéter l'utilisateur, et le corriger à la
bonne place. Période : `$ARGUMENTS` jours (30 par défaut).

Outils fournis, dans le dossier de ce skill (le chemin est donné en tête du skill
chargé) : `sessions.py`, lecture seule des transcripts de Claude Code
(`~/.claude/projects/`), sans réseau ni dépendance, et `guide-classement.md`, la grille
des sous-agents. `<dossier>` désigne un dossier de travail temporaire (le scratchpad de
la session, sinon un dossier de `/tmp`), jamais un dépôt git.

## Règles permanentes

- **Rien ne s'applique sans accord**, correction par correction. Une correction acceptée
  suit le circuit de l'utilisateur tel que son `CLAUDE.md` le décrit (branche et PR pour
  une règle versionnée, note pour une préférence, tâche pour une suite de travail).
- **Données privées** : les lots contiennent les messages de l'utilisateur et parfois des
  noms de clients. Ils restent dans `<dossier>`, hors de tout dépôt. Le rendu ne cite ni
  client ni extrait de message long.
- **Coût** : seules les étapes 2, 5 et 6 appellent des modèles (l'étape 5 reclasse deux
  périodes par correction passée). Annoncer le nombre de messages et de sous-agents
  avant chaque classement.
- Langue et ton : ceux de l'utilisateur et de son `CLAUDE.md`.

## 1. Faits

```bash
python3 <dossier du skill>/sessions.py faits --jours N --dossier <dossier>
```

Lire `<dossier>/faits.md` : temps actif (écarts entre événements plafonnés à 5 minutes),
outils et leurs erreurs, refus, interruptions, compactions, skills déclenchés, modèles,
tokens, sessions les plus lourdes ; seuls les messages tapés sont filtrés par leur date,
les autres faits couvrent les sessions entières. Le script écrit aussi les lots de messages à classer
(`<dossier>/lots/lot-NN.jsonl`, un lot pour 400 messages environ, 8 au plus ; le premier
message de chaque session et les simples accords en sont exclus).

## 2. Classement par sous-agents

- Zéro message à classer : passer à l'étape 3.
- Lancer un sous-agent par lot, modèle léger (Sonnet), tous dans le même message. Prompt
  de chacun : lire en entier `guide-classement.md`, puis `lot-NN.jsonl` par tranches,
  sans sauter de ligne ; écrire `lot-NN.resultats.jsonl` dans le même dossier, une ligne
  JSON par message, même ordre et même nombre de lignes ; vérifier le compte et la
  validité du JSON ; ne modifier aucun autre fichier ; ne recopier aucun extrait de
  message ; rapport en 3 lignes.
- Attendre toutes les notifications. Un lot au compte faux (l'étape 3 le signale en tête
  de `synthese.md`) : relancer son sous-agent sur les lignes manquantes seulement, jamais
  les deviner.

## 3. Synthèse chiffrée

```bash
python3 <dossier du skill>/sessions.py synthese --dossier <dossier>
```

`<dossier>/synthese.md` compte les types, puis groupe corrections, frustrations et
relances par cible et par cause, avec le nombre de sessions touchées et les règles
attendues.

## 4. Diagnostic (le travail de la session)

1. Regrouper les règles proches d'un même groupe ; compter occurrences et sessions.
2. Contrôler 2 à 3 cas réels par groupe dans les lots (le message et `claude_avant`) : le
   classement tient-il ? Un groupe qui ne tient pas sort du bilan.
3. Pour chaque groupe retenu, vérifier la présence de la règle (`grep` dans le
   `CLAUDE.md` global et celui du projet, le skill visé, les notes de consignes que le
   `CLAUDE.md` désigne) :
   - écrite et ignorée : la rendre mécanique (hook, script de contrôle, étape vérifiée du
     skill) plutôt que la répéter ;
   - absente : proposer la phrase exacte et son emplacement ;
   - outil fragile : proposer le contournement, ou une tâche dans le suivi de
     l'utilisateur.
4. Ajouter les faits de l'étape 1 qui pèsent : erreurs d'outils récurrentes, refus
   répétés, sessions trop lourdes ou trop compactées, modèles et tokens.
5. Rendre 3 à 7 corrections, classées par gain attendu, chacune avec : constat chiffré,
   cause, correction proposée, emplacement.

## 5. Effet des corrections déjà appliquées

Quand un bilan précédent a mené à des corrections (sa date figure dans le suivi ou les
notes de l'utilisateur) : relancer les étapes 1 à 3 sur la même durée avant et après la
date de chaque correction, dans deux dossiers distincts (`--jusqu` à la veille de la
correction pour la période d'avant), et comparer le groupe visé, rapporté au nombre de
sessions. Verdict par correction :
- baisse nette : la garder ;
- stable ou hausse : relire 2 ou 3 cas d'après la date, puis proposer de la rendre
  mécanique ou de la reformuler ;
- trop peu de recul (moins de deux semaines après) : le dire, sans conclure.

## 6. Appliquer une correction acceptée

1. Avant d'écrire la nouvelle version d'une règle ou d'un skill, sortir des lots les cas
   réels de sa cible (30 au plus) et faire relire la version proposée contre ce banc par
   un sous-agent léger : pour chaque cas, couvert, non couvert ou sans objet, avec la
   phrase qui le couvre. Un cas grave non couvert : reprendre la version.
2. Écrire la correction par le circuit de l'utilisateur, sur son accord.
3. Noter sa date et le groupe mesuré dans le suivi de l'utilisateur, pour l'étape 5 du
   prochain bilan.

## Rendu

En tête, l'effet des corrections passées (étape 5) quand il y en a. Puis les faits qui
pèsent en cinq lignes au plus, et les corrections numérotées. Terminer par une seule
question : quelles corrections appliquer.
