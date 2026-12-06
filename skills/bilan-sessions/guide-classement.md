# Guide de classement des messages

Chaque ligne d'un lot est un message tapé par l'utilisateur dans une session Claude Code (`texte`), avec la fin du dernier texte de Claude juste avant (`claude_avant`), les outils appelés par Claude depuis le message précédent (`outils_avant`), les skills de la session (`skills_session`) et un drapeau `apres_interruption` (l'utilisateur a coupé Claude juste avant). Le but : repérer ce que Claude fait mal ou fait répéter, pour corriger les consignes, les skills et les hooks.

## Sortie

Un fichier JSONL, une ligne par message du lot, dans le même ordre, sans en sauter aucune :

```
{"id": "...", "type": "demande"}
{"id": "...", "type": "correction", "cause": "consigne-ignoree", "regle": "...", "cible": "claude-md", "gravite": 2}
```

## type (obligatoire, une valeur)

- `correction` : l'utilisateur dit que Claude s'est trompé, a mal fait, a oublié, doit refaire autrement.
- `frustration` : agacement ou reproche sans consigne précise (« toujours pas », « encore ? »).
- `relance` : l'utilisateur attend et relance (« alors ? », « tu en es où ? ») ou redemande ce qui était déjà demandé.
- `precision` : l'utilisateur complète sa demande ou répond à une question de Claude, sans reproche.
- `demande` : nouvelle demande ou suite normale du travail.
- `validation` : accord, go, merci, choix entre options proposées.
- `autre` : le reste (collage de journaux, fichiers, test).

Entre `correction` et `precision` : c'est une correction seulement quand Claude avait fait ou dit quelque chose que l'utilisateur rejette.

## Pour correction, frustration et relance seulement

`cause`, une valeur :
- `consigne-ignoree` : une règle déjà écrite (`CLAUDE.md`, skill, charte) n'a pas été appliquée.
- `oubli-contexte` : une information déjà donnée (dans la session ou une précédente) est oubliée.
- `mauvaise-comprehension` : Claude a compris autre chose que la demande.
- `erreur-factuelle` : affirmation fausse, contenu inventé, chiffre faux.
- `travail-incomplet` : annoncé fini et pas fait, pas vérifié, ou à moitié.
- `bug-livre` : le code ou le livrable ne marche pas.
- `initiative-non-voulue` : Claude a fait plus, autre chose, ou une action non demandée.
- `trop-de-questions` : Claude demande ou attend une confirmation au lieu d'agir.
- `forme` : longueur, langue, jargon, présentation, ton, style d'écriture.
- `lenteur` : trop long, attente.
- `outil-environnement` : serveur MCP, navigateur, permission, connecteur, machine.
- `autre`.

`regle` : en 20 mots au plus, la règle ou l'attente à retenir, écrite comme une consigne (« Toujours répondre en français dans les résumés »). Aucun nom de personne ni donnée de client.

`cible` : où la correction devrait vivre : `claude-md`, `skill:<nom>` (nom du skill concerné, pris dans `skills_session` quand c'est lui), `hook`, `notes` (préférence ou décision de l'utilisateur, à ranger dans sa base de notes), `outil:<nom>`, ou `aucune`.

`gravite` : 1 gêne légère, 2 travail à refaire, 3 risque réel (client, données, argent, production) ou colère nette.

## Règles

- Classer chaque ligne, sans en inventer ni en sauter.
- Ne recopier aucun extrait des messages dans la sortie.
- Les messages familiers, avec fautes ou dictés à la voix, sont normaux : lire l'intention.
