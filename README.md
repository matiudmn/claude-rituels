# Rituels pour Claude Code

Huit rituels en français pour cadrer le travail avec Claude Code : la boîte mail, la journée, la session, le chantier client et le bilan du mois.

| Rituel | Quand | Ce qu'il fait |
|---|---|---|
| `ouverture-session` | Au démarrage d'un chantier de code | Cadre le projet et l'état git, reprend le contexte, fixe un objectif vérifiable, prescrit 3 à 5 skills adaptés, ouvre un worktree dédié et affiche la feuille de route |
| `cloture-session` | Avant de fermer la session | État des lieux, passes qualité adverses, scan des secrets avant tout commit, git, retrait du worktree, mise à jour de la mémoire |
| `bras-droit` | Quand vous déléguez un chantier entier | Claude pilote comme un directeur technique : il découpe, délègue à des sous-agents, vérifie par la preuve et vous réserve les décisions irréversibles |
| `programme` | Le matin, au premier « bonjour » | Lit votre liste de tâches et votre agenda, range la journée en deux blocs de 2 h sur un seul chantier et une heure de petites tâches, compare la charge au temps disponible et propose ce qui glisse |
| `fin-chantier` | À la fin d'un chantier client | Cadre par quelques questions, estime le temps réel par poste, prépare le brouillon du mail de récap au client (jamais envoyé) et met à jour votre CRM quand vous en tenez un |
| `tri-mails` | Chaque matin, avant le programme | Lit chaque fil reçu, pose une action et un classement, crée une tâche par action attendue, programme les relances à 10 jours et archive tout ce qui ne vous attend pas |
| `reponses-mails` | Juste après le tri | Prépare un brouillon dans chaque fil à répondre et les relances dues, dans votre style, avec des blancs pour ce qu'il ignore ; n'envoie jamais rien |
| `bilan-sessions` | Une fois par mois | Extrait les faits de vos sessions, fait classer vos corrections par des sous-agents et propose 3 à 7 corrections chiffrées de vos consignes, skills et hooks |

Deux agents accompagnent le mode bras droit :

- `bd-executant` : implémente un lot borné, sans committer ni franchir de porte.
- `bd-verificateur` : contrôle un lot livré à contexte vierge, par la preuve, sans rien modifier.

## Pourquoi ces rituels

Je suis Matthieu Daumain, consultant en visibilité Google & IA. Je code une bonne partie de mes outils avec Claude Code, et ces rituels sont nés de mes sessions : une session = un chantier, un objectif vérifiable, et une fermeture propre.

Trois principes les traversent :

- **La preuve avant le « c'est fait »** : un test vu rouge puis vert, un build, une capture. Une affirmation d'agent n'est pas une preuve.
- **Des portes claires** : Claude décide seul des micro-choix et vous garde les actions irréversibles (suppression, merge, déploiement, envoi, publication, dépense).
- **La sobriété en tokens** : peu de sous-agents, un modèle fixé à chaque appel, une seule vérification par lot.

## Nouveautés de la version 1.4

`reponses-mails` prépare de quoi répondre, au lieu d'un texte à trous :

- un brouillon, seulement quand la réponse est courte et que tout ce qu'elle dit se trouve dans le fil, la tâche ou le CRM ;
- un dossier de réponse pour le reste, posé sur la tâche du fil : les demandes numérotées, les faits trouvés avec leur source, ce qui reste à trancher, une recommandation ;
- une relance s'efface quand l'échange continue dans un autre fil, et un client en reçoit une seule par passage.

## Nouveautés de la version 1.3

La 1.3.1 corrige ce qu'une revue a relevé : le premier tri des mails passe sur accord au lieu de rester à blanc, les relances et les fils lancés par vous sont suivis, `bilan-sessions` filtre les messages par leur date, vide ses anciens lots et signale un lot incomplet, `fin-chantier` lit les horodatages réels et cherche les récaps déjà envoyés.

Deux rituels pour la boîte mail, à lancer à la demande ou chaque matin par une tâche planifiée (`/schedule`) :

- `tri-mails` : la boîte à zéro. Deux libellés par fil, une action (`@Répondre`, `@Action`, `@En attente`, `@Compta`, `@Info`, `@Perso`) et un classement ; une tâche par action, sans doublon, avec le lien du fil ; relance au bout de 10 jours sans réponse ; archivage de tout le reste, jamais de suppression. Le premier passage propose sans rien toucher, et un fichier de règles apprises garde vos corrections.
- `reponses-mails` : un brouillon prêt à relire dans chaque fil `@Répondre`, et les brouillons de relance dus, dans le style de votre `CLAUDE.md`. Rien ne part sans vous. Un CRM, quand vous en tenez un, reçoit un échange par message utile.

## Nouveautés de la version 1.2

Trois rituels rejoignent le catalogue, en version générique : ils lisent votre `CLAUDE.md` pour trouver vos outils au lieu d'en supposer.

- `programme` : le programme du jour, depuis n'importe quelle liste de tâches (fichier ou outil connecté). Deux blocs de 2 h, chacun sur un seul chantier, avec le texte prêt à coller qui ouvre sa session ; une heure de petites tâches ; retards, relances, échéances à 7 jours ; charge comparée au temps disponible, rendez-vous et absences déduits. Rien ne s'écrit sans votre accord.
- `fin-chantier` : le récap client de fin de chantier. Coupure contre la double facturation, temps réel par poste (avant-vente exclue, postes offerts à part), brouillon du mail de récap avec un seul tableau d'heures. L'écriture dans un CRM, la suite en tâches et la fiche client sont optionnelles et suivent votre `CLAUDE.md`.
- `bilan-sessions` : le bilan de vos sessions Claude Code. Un script en lecture seule, sans réseau ni dépendance (`sessions.py`), tire les faits des transcripts ; des sous-agents classent vos messages avec une grille fournie ; le bilan rend 3 à 7 corrections chiffrées et mesure l'effet des corrections passées.

## Nouveautés de la version 1.1

`ouverture-session` :

- Fraîcheur du point de reprise : des commits arrivés depuis, et tout ce qu'il affirme repasse en « à vérifier d'abord ».
- Provenance de chaque fait repris (`lancé`, `lu`, `supposé`), un `supposé` se vérifie avant de devenir un critère.
- Pistes écartées relevées avec leur raison, pour ne pas reproposer une approche déjà refusée.
- Questions « pas encore définies » séparées des critères et levées par un pas d'exploration avant de coder.

`cloture-session` :

- Filtre avant d'écrire une leçon : preuve citée mot pour mot et niveau de confiance.
- Contrefactuel, forme la plus solide (test ou contrôle automatique avant la note) et chasse aux doublons.
- Contrôles rejoués sur le résultat fusionné avec la branche principale avant de proposer le merge.
- Corps de PR qui dit si le merge est réversible ou sans retour, et ce qu'il touche.

`bras-droit` et ses agents :

- Journal des décisions tenu au fil de l'eau, chaque choix avec ce qu'il coûte s'il est faux.
- Fichier d'avancement hors git, qui fait foi après une compaction ou une reprise.
- Critères de lot écrits comme un contrat, dont ce qui ne doit pas changer.
- Deux verdicts par critère, en local et sur la cible (production, vrai compte).
- Plafond de correction : une relance, puis un modèle au-dessus, puis Claude tranche lui-même.
- Preuves de tous les lots rejouées sur l'état final après intégration.
- `bd-executant` : rapport complet dans un fichier, réponse de 15 lignes au plus avec quatre états, aucun agent imbriqué.
- `bd-verificateur` : jamais orienté par son brief, rubrique « Impossible à vérifier depuis le diff ».

## Installation

Dans Claude Code :

```
/plugin marketplace add MatiuDmn/claude-rituels
/plugin install rituels@claude-rituels
```

Les rituels se lancent ensuite par leur nom (`/rituels:ouverture-session`, `/rituels:cloture-session`, `/rituels:bras-droit`, `/rituels:programme`, `/rituels:fin-chantier`, `/rituels:bilan-sessions`, `/rituels:tri-mails`, `/rituels:reponses-mails`) ou se déclenchent seuls quand vous dites « nouvelle session », « fin de session », « prends le lead », « le programme du jour », « fais le récap client », « bilan des sessions », « trie mes mails » ou « prépare mes réponses ».

## Adapter à votre environnement

Les rituels ne supposent aucun outil en particulier. Ils lisent votre `CLAUDE.md` global pour savoir où vivent vos affaires. Pour qu'ils en tirent le meilleur, indiquez-y :

- le dossier où se trouvent vos projets ;
- votre suivi de projets et votre liste de tâches, quand vous en tenez (fichier, tableau, outil), avec les champs utiles (état, priorité, chantier, date prévue, échéance, durée estimée) ;
- votre temps de travail estimé par jour, quand il diffère de 5 h ;
- votre CRM et votre outil de mail, quand vous voulez que `fin-chantier`, `tri-mails` et `reponses-mails` s'en servent, vos adresses, votre charte d'écriture et votre signature ;
- l'emplacement du fichier des règles apprises du tri, et la phrase qui autorise le tri sans relecture quand vous lui faites confiance ;
- votre base de notes, quand vous en avez une (Obsidian, Notion...) ;
- le dossier de sauvegarde des fichiers non versionnés ;
- votre politique git (par exemple : confirmer avant chaque commit, ou jamais de merge sans accord).

Vos règles priment toujours sur celles des rituels.

## Skills cités

Les rituels citent des skills pour chaque type de travail (tests d'abord, diagnostic de bug, design frontend, revue de sécurité...). Quand l'un d'eux manque chez vous, Claude applique le principe qu'il porte et continue. `/code-review`, `/simplify` et `security-review` sont fournis avec Claude Code.

## Licence

MIT. Reprenez, adaptez, améliorez. Un retour sur ce qui marche chez vous me fera plaisir.
