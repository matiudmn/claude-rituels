---
name: fin-chantier
description: Rituel de fin de chantier client. Cadre le périmètre par quelques questions directes (client, fenêtre, postes offerts ou exclus, suite), reconstitue le travail réellement fait, estime le temps facturable par poste à partir du temps réel passé, puis prépare le brouillon du mail de récap au client (travail réalisé et détail des heures), jamais envoyé par l'agent. Écrit dans le CRM, le suivi de tâches et la fiche client seulement quand le CLAUDE.md les décrit, et sur accord. Utiliser quand l'utilisateur termine un chantier client (fin de journée, chantier d'un ou deux jours), dit « le chantier est terminé », « fais le récap client », « récap pour le client ».
argument-hint: [client] [contexte éventuel]
---

# Fin de chantier client

Cadrer d'abord (étape 0), puis produire dans cet ordre :

1. la reconstitution du travail réalisé ;
2. le tableau du temps facturable par poste, validé par l'utilisateur ;
3. le brouillon du mail de récap au client, jamais envoyé par l'agent ;
4. selon le `CLAUDE.md` : l'écriture dans le CRM, la suite en tâches, la fiche client.

Le tableau validé à l'étape 2 alimente tout le reste. Arguments : `$ARGUMENTS` (client,
précisions sur le périmètre).

## Règles permanentes

- **Ne jamais inventer ni embellir** : seul le travail réellement fait entre dans le récap.
  Un doute sur un point se pose en question avant de rédiger.
- **Ne jamais facturer deux fois** : ce qu'un précédent récap a couvert ne revient ni
  dans le mail, ni dans le CRM, ni dans les notes.
- **Aucun envoi** : le mail reste un brouillon que l'utilisateur relit et envoie.
- **Aucune écriture hors conversation sans accord** : CRM, suivi de tâches, notes.
- **Vos règles d'abord** : le `CLAUDE.md` global (et celui du projet) dit où vivent le
  CRM, le suivi de tâches, les notes clients, l'outil de mail, le style d'écriture et la
  signature. Il prime sur ce skill. Ce qu'il ne décrit pas, ce skill ne l'écrit pas.
- Langue et ton : ceux de l'utilisateur et de son `CLAUDE.md`.

## Étape 0 : cadrage par questions directes (avant tout le reste)

But : savoir quoi faire tout de suite, sans allers-retours pendant le rituel.

1. Déduire d'abord de la conversation et de `$ARGUMENTS` : le client, la fenêtre probable,
   les livrables produits.
2. **Coupure contre la double facturation** : chercher le dernier récap déjà fait pour ce
   client, dans la conversation (un marqueur de clôture de l'étape 6), dans les mails
   envoyés au client (objet « Récap » ou « Point »), dans sa fiche client et dans le CRM
   quand le `CLAUDE.md` en décrit un (dernière mission ou dernière saisie de temps
   close). La
   coupure est le plus récent des deux ; la fenêtre démarre juste après. Sans aucun
   précédent : tout le travail depuis le début de la conversation.
3. **Saisie déjà commencée ?** Une mission ou des temps saisis à la main dans le CRM pour
   cette fenêtre sont la matière du rituel : les reprendre, ne jamais en créer une seconde
   série à côté.
4. **Reprise après échec** : seul un récap dont le marqueur de clôture a été émis compte
   comme précédent. Un passage interrompu reprend à la première étape non faite, pour
   la même fenêtre, en vérifiant ce qui existe déjà avant toute création.
5. **Ce qui manque** : email du client, prénom(s) à saluer, tutoiement ou vouvoiement.
   Chercher d'abord dans le CRM, les notes clients et les derniers échanges de mail
   quand ces sources existent.
6. Poser en **une seule fois** (un seul appel de l'outil de questions, jamais en
   cascade ; quatre questions au plus par appel, donc regrouper les manques en une
   seule) les questions dont la réponse n'est pas certaine :
   - **Client** : lequel, quand plusieurs projets ont été touchés.
   - **Fenêtre** : la confirmer en cas de doute, et demander quel travail hors session
     (à la main, autre session, autre jour) doit entrer.
   - **Facturation** : des postes à exclure ou à offrir ?
   - **La suite** : des prochaines étapes à annoncer au client, et lesquelles deviennent
     des tâches, à quelle date ?
   - **Ce qui manque** au point 5.
   Ne jamais poser une question dont la réponse se déduit. Rien d'incertain : ne rien
   poser.
7. Annoncer le cadrage retenu en deux lignes, par exemple « Cadrage : client X, fenêtre
   depuis le point de 11 h 20, rien à exclure, suite : refonte de la page contact. »

## Étape 1 : reconstituer le travail réalisé

1. Lister les tâches réellement effectuées dans la fenêtre, et seulement elles. Des temps
   déjà saisis dans le CRM sont la première source : ils disent ce qui est déjà compté.
2. Chantier sur plusieurs sessions ou plusieurs jours : compléter avec
   `git log --since=<coupure>` dans le dépôt du client et le travail hors session validé
   à l'étape 0.
3. Regrouper en postes de travail cohérents (intégration, SEO technique, contenu,
   corrections...).

## Étape 2 : temps facturable (validé avant le reste)

Le temps d'un poste est le **temps réel actif** passé dessus dans la fenêtre (échanges,
supervision, itérations, vérifications), hors temps mort et hors attente de tâches
autonomes. Pas de moyenne avec un « équivalent humain » : elle surévalue.

- S'appuyer sur des horodatages réels, en retirant les grandes pauses : les transcripts
  de Claude Code (`~/.claude/projects/<dossier du projet>/*.jsonl`, champ `timestamp` de
  chaque ligne) et `git log --format='%ad %s' --since=<coupure>`. Le modèle ne voit pas
  l'heure des messages : sans ces sources, le tableau est une estimation, et le dire.
  Estimer honnêtement, sans gonfler ni minorer, au pas de 5 minutes.
- **Avant-vente exclue** : prospection, proposition commerciale, devis, présentation
  d'une nouvelle offre, même à un client existant. Elle ne figure nulle part.
- **Poste offert** (geste commercial décidé à l'étape 0) : décrit dans le mail avec la
  mention « offert », absent du tableau des heures et du total, absent des temps
  facturables du CRM, cité dans le résumé de la mission pour en garder la trace.
- Un temps déjà saisi à la main est une mesure : il reste tel quel.

Présenter le tableau :

| Poste | Temps facturable | Origine |
|---|---|---|
| ... | 1 h 25 | ajouté par le rituel |
| ... | 0 h 40 | déjà saisi |
| **Total** | **2 h 05** | |

Attendre la validation explicite : l'utilisateur ajuste. Seuls les postes « ajouté par
le rituel » donneront lieu à une écriture à l'étape 4.

## Étape 3 : brouillon du mail de récap

**Jamais d'envoi.** Avec un outil de mail connecté (serveur MCP ou commande désignés par
le `CLAUDE.md`), créer un brouillon ; sans outil, donner le texte complet dans la
réponse, prêt à copier.

- **Style** : celui du `CLAUDE.md` (charte d'écriture, mots à éviter, tutoiement ou
  vouvoiement, signature). Une charte désignée se lit avant de rédiger, et le texte se
  contrôle contre elle avant le brouillon.
- **Destinataire** : l'email trouvé à l'étape 0, vérifié dans le dernier échange quand
  il existe ; à défaut, demandé avant de créer le brouillon.
- **Objet** : naturel, avec la date ou la plage exacte (« Récap des travaux du 10 juin »,
  « Point sur le site, du 1er au 10 juin 2026 »).
- **Contenu** :
  - salutation au(x) prénom(s), au registre retenu ;
  - une intro qui porte la fenêtre exacte (jour, mois, année), jamais le seul mois ;
    pour un point d'étape, la continuité depuis le précédent (« voici la suite depuis mon
    point du 3 juin ») et aucun poste déjà décrit ;
  - un bloc par poste : ce qui a été fait, pourquoi, et le bénéfice concret, en langage
    non technique, sans durée ;
  - **les heures à un seul endroit** : le tableau récapitulatif (une ligne par poste, puis
    le total), introduit par une phrase du type « voici le temps passé sur chaque poste » ;
    ni tarif, ni badge de temps à côté des postes ;
  - « La suite » quand des prochaines étapes ont été retenues ;
  - formule de fin et signature de l'utilisateur.
- **HTML** : quand l'outil de mail l'accepte, un HTML simple en tableaux, lisible sans
  aucune couleur de fond (certains clients de mail les retirent) : texte toujours foncé,
  structure portée par les bordures. Le gabarit d'email que le `CLAUDE.md` désigne
  l'emporte. Toujours fournir aussi une version texte brut.
- Montrer le rendu pour validation, puis créer le brouillon, puis le relire (destinataire,
  objet) et donner son lien quand l'outil en rend un.

## Étape 4 : CRM, suite et fiche client (selon le `CLAUDE.md`, sur accord)

Chaque point saute quand le `CLAUDE.md` ne décrit pas l'outil concerné. Relire les
champs exacts dans le `CLAUDE.md` ou le schéma de l'outil avant d'écrire, jamais de
mémoire. Relire chaque entité écrite avant de l'annoncer.

1. **CRM** :
   - **Client absent** : chercher d'abord un prospect du même nom ; créer ou convertir le
     client seulement sur accord, avec les valeurs données par l'utilisateur, jamais
     déduites.
   - **Mission** : reprendre la mission saisie à la main quand elle existe (étape 0.3),
     sinon en créer une, nommée « <Client> : <objet> (<fenêtre>) », avec ses dates et un
     résumé en quelques phrases. Une mission offerte ou incluse dans un forfait se marque
     comme telle seulement quand l'utilisateur le dit : un total à 0 h ne suffit pas.
   - **Temps** : une saisie par poste « ajouté par le rituel », mêmes valeurs que le mail.
   - **Contrôle de cohérence (bloquant)** : le total relu dans le CRM égale le total
     validé à l'étape 2, saisies existantes comprises. Une divergence (saisie manquante,
     doublon, lien absent) se corrige avant l'étape 6.
   - **Coordonnées** : un email, un prénom ou un registre appris pendant le rituel
     s'écrit dans le CRM, sur accord, pour ne plus être redemandé.
2. **La suite en tâches** : chaque prochaine étape retenue à l'étape 0 devient une tâche
   dans le suivi de l'utilisateur, avec sa date ou en réserve. Lister d'abord les tâches
   ouvertes du client : une étape déjà présente se reprend au lieu d'être recréée.
3. **Fiche client** dans la base de notes : la relire en entier, puis réécrire son état
   (livré, en cours, points ouverts, suite) à l'endroit concerné, sans journal ajouté
   en fin de note. Le total d'heures peut y figurer ; le détail vit dans le CRM.

## Étape 5 : confirmer

Une ligne par livrable : brouillon (prêt, jamais envoyé, lien), CRM (mission, temps,
contrôle du total), tâches créées ou reprises, fiche client.

## Étape 6 : marqueur de clôture

Terminer par une ligne qui borne ce récap pour le prochain de la conversation, par
exemple : « Fin de chantier clôturée, client X : fenêtre du 3 au 5 juin 2026, total
4 h 35. Brouillon prêt, CRM et suite à jour. » C'est la coupure que l'étape 0 du
prochain récap utilisera.
