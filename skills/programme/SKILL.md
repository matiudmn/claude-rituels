---
name: programme
description: Programme du jour, lu dans la liste de tâches que le CLAUDE.md désigne (fichier, tableau ou outil connecté). Range la journée en deux blocs de 2 h, chacun sur un seul chantier (client, produit ou projet), et une séance d'1 h de petites tâches, avec pour chaque bloc un texte prêt à coller qui ouvre sa session Claude ; liste aussi les retards, les relances dues, ce qui attend une validation, les échéances des sept prochains jours et les rendez-vous de l'agenda, puis compare la charge au temps disponible et propose ce qui glisse. N'écrit rien sans accord. Utiliser quand l'utilisateur ouvre sa journée par « bonjour », « salut », « c'est parti », « au travail » (seul ou presque, en début de session), ou demande « qu'est-ce qu'il y a au programme », « le programme du jour », « qu'est-ce que je fais aujourd'hui », « ma journée ».
argument-hint: [date AAAA-MM-JJ, aujourd'hui par défaut]
---

# Programme du jour

Date lue : `$ARGUMENTS` quand c'est une date, sinon aujourd'hui (fuseau de
l'utilisateur). Un samedi ou un dimanche : le dire en une ligne et donner le programme du
lundi suivant, sauf quand le `CLAUDE.md` décrit d'autres jours de travail.

## Règles permanentes

- **Lecture seule par défaut** : aucune écriture (date, état, tâche, agenda) sans accord
  explicite, élément par élément ou pour un plan montré en entier.
- **La méthode** : deux blocs de 2 h, chacun sur un seul chantier, et une séance d'1 h de
  petites tâches. Ouvrir dix chantiers dans la journée coûte plus que les tâches
  elles-mêmes : le programme regroupe, il ne disperse pas.
- **Ne jamais inventer** : une tâche, une durée ou un rendez-vous absent des sources ne
  s'écrit pas. Une durée manquante se signale.
- Langue et ton : ceux de l'utilisateur et de son `CLAUDE.md`. Ses règles priment sur
  celles de ce skill (capacité, jours ouvrés, outils, champs).

## 0. Trouver les sources

Lire le `CLAUDE.md` global (et celui du dossier courant) pour savoir :

- **où vit la liste de tâches** : un fichier (`TODO.md`, tableau markdown, CSV), un outil
  connecté par un serveur MCP ou une commande, et comment le lire ;
- **les champs** qu'elle porte, ou leurs équivalents : titre, état (dont « à valider »
  et « en attente d'un tiers »), date de relance, priorité, chantier
  (client, produit ou projet), date prévue, échéance, durée estimée, lien ;
- **l'agenda**, quand un connecteur d'agenda est disponible ;
- **la capacité** : 5 h de travail estimé par jour ouvré par défaut (deux blocs de 2 h et
  une séance d'1 h), ou la valeur que le `CLAUDE.md` fixe ;
- **le dossier des projets**, pour le texte d'ouverture des blocs.

Aucune liste de tâches désignée : le dire, demander où elle vit en une question, et
proposer d'ajouter la réponse au `CLAUDE.md` pour ne plus la redemander. Aucun agenda :
le dire en une ligne et continuer sans rendez-vous.

## 1. Lire

- Toutes les tâches ouvertes de la liste, avec leurs champs.
- L'agenda du jour lu, et celui des sept jours qui suivent pour les échéances.
- **Rendez-vous qui réduisent la capacité** : un rendez-vous professionnel à heure fixe et
  occupé (client, prospect, partenaire, fournisseur : invité extérieur, visio, nom d'un
  client ou d'un projet dans le titre). Ne comptent pas : sport, repas, santé, famille,
  événement marqué privé, journée entière, disponibilité libre. Un rendez-vous douteux ne
  compte pas et se cite en une ligne (« à confirmer : pro ou perso ? »).
- **Absences** : un événement occupé de 4 h ou plus pendant la journée de travail compte
  pour ses heures, même privé, sans question.

## 2. Composer

Sections, dans cet ordre, chacune omise quand elle est vide :

1. **Rendez-vous** : heure, objet court, durée. Un événement privé se lit
   « indisponible », sans détail.
2. **Aujourd'hui, en blocs** :
   - Éléments du jour : prévus à la date lue, ou en cours.
   - Les grouper par chantier (client, sinon produit, sinon projet). Un chantier qui pèse
     au moins 1 h fait un bloc ; deux blocs au plus, les plus chargés ; un bloc prend
     2 h au plus, par priorité, et le surplus de son chantier glisse au jour suivant
     (section 3) ; tout le reste va dans la séance d'1 h.
   - **Bloc 1** et **Bloc 2** : le chantier en titre, son total d'heures, puis une ligne
     par élément (titre, lien quand il existe, durée entre parenthèses), par priorité.
   - Sous chaque bloc, le texte prêt à coller qui ouvre sa session Claude, dans un bloc
     de code :

     ```text
     Chantier <chantier>, bloc de 2 h du <JJ/MM>. Traite dans l'ordre ces tâches, une par une, et marque chacune faite une fois terminée :
     - <titre> (<durée> h)
     Lis d'abord la description de chacune : elle peut porter ses propres consignes. Dossier de travail : <dossier>. Au bout de 2 h de mon temps, arrête-toi et fais le point avec moi sur ce qui reste.
     ```

     `<dossier>` : le dossier du chantier dans le dossier des projets, vérifié par `ls` ;
     la phrase du dossier saute quand aucun n'existe.
   - **Séance d'1 h, petites tâches** : une ligne par élément, le chantier en tête de
     ligne. Les relances dues du jour en font partie.
3. **En retard** : date prévue ou échéance avant la date lue, hors éléments en attente
   d'un tiers.
4. **Relances dues** : éléments en attente d'un tiers dont la date de relance est
   atteinte.
5. **À valider** : éléments qui attendent une décision ou une relecture de l'utilisateur.
6. **Échéances à 7 jours**.
7. **À trier** : nombre d'éléments sans état, sans date ou sans durée, avec un rappel de
   les qualifier.

## 3. Charge et temps disponible

- **Capacité du jour** = capacité de base, moins les rendez-vous pros et les absences.
- **Charge** = somme des durées d'Aujourd'hui (séance d'1 h et relances dues
  comprises) et d'En retard, chaque élément compté une seule fois : un élément déjà dans
  Aujourd'hui ne se recompte pas en retard. Un élément sans durée compte 0,25 h, et le
  dire. Calculer dans le shell, pas de tête.
- Une ligne de bilan : « Charge 5,5 h pour 4 h de capacité ».
- **Débordement** : proposer, chantier par chantier, ce qui glisse au prochain jour
  ouvré qui a de la place, ce qui passe en réserve, ce qui se découpe. Une échéance ne se
  déplace jamais sans accord explicite. Séance d'1 h trop pleine : proposer ce qui peut
  glisser au lendemain.
- **Sous-charge** : proposer les éléments à avancer depuis les jours suivants, par
  priorité, sur le même chantier qu'un bloc quand c'est possible.
- Aucun changement à proposer : le dire en une ligne, sans question.

## 4. Écrire (seulement sur accord)

- Les déplacements acceptés s'écrivent par le moyen que le `CLAUDE.md` décrit pour la
  liste (édition du fichier, outil connecté, commande). Relire ensuite la liste et donner
  la nouvelle composition du jour.
- Un élément fait aujourd'hui se marque fait sur demande.
- Aucune autre écriture sans accord distinct. Une suite de travail découverte en route
  devient une tâche de la liste, pas une note volante.

## Forme

Court, lisible en trente secondes : pas de commentaire sur chaque ligne. Terminer par une
seule question quand une décision attend l'utilisateur (« J'applique ces
déplacements ? », ou l'élément par lequel commencer).
