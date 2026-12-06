#!/usr/bin/env python3
"""Faits des sessions Claude Code, en lecture seule et sans réseau.

  sessions.py faits --jours 30 --dossier <dossier> [--jusqu AAAA-MM-JJ] [--lots K] [--racine ~/.claude/projects]
      écrit <dossier>/faits.md (temps, outils, erreurs, refus, interruptions,
      skills, modèles, tokens) et <dossier>/lots/lot-NN.jsonl (messages tapés
      par l'utilisateur, à classer par des sous-agents).
  sessions.py synthese --dossier <dossier>
      lit les lot-NN.resultats.jsonl et écrit <dossier>/synthese.md.

Les lots contiennent les messages de l'utilisateur : ils restent en local.
"""

import argparse
import collections
import datetime as dt
import glob
import json
import os
import re

PAUSE_MAX = 300
CONTEXTE_MAX = 600
TEXTE_MAX = 1500
RAPPEL = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
NON_HUMAIN = ("<", "Base directory for this skill", "This session is being continued",
              "[Request interrupted", "Caveat:", "[Image")
INTERRUPTION = "[Request interrupted"
COMPACTION = "This session is being continued"
BRIEFS = ("Background (from the session", "Here is a note offered by a side agent")
COMMANDE = re.compile(r"<command-name>/?([^<\s]+)</command-name>")
ACCORDS = re.compile(r"^(ok|oui|go|yes|merci|parfait|top|vas-y|d'accord|ça marche)[ !.]*$", re.I)
REFUS = re.compile(r"doesn't want to proceed|was rejected|has been denied", re.I)


def horodatage(iso):
    try:
        d = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def texte_utilisateur(contenu):
    if isinstance(contenu, str):
        brut = contenu
    elif isinstance(contenu, list):
        brut = "\n".join(b.get("text", "") for b in contenu if isinstance(b, dict) and b.get("type") == "text")
    else:
        return ""
    return RAPPEL.sub("", brut).strip()


def analyser(chemin):
    s = collections.Counter()
    outils, erreurs, skills, modeles = (collections.Counter() for _ in range(4))
    noms, vus, dates, messages = {}, set(), [], []
    dernier_texte, outils_tour, interrompu, cwd = "", [], False, None
    with open(chemin, errors="ignore") as f:
        for ligne in f:
            try:
                d = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            if not isinstance(d, dict) or d.get("isSidechain"):
                continue
            cwd = cwd or d.get("cwd")
            quand = horodatage(d.get("timestamp"))
            dates.append(quand)
            m = d.get("message") or {}
            if d.get("type") == "assistant":
                if m.get("id") not in vus:
                    vus.add(m.get("id"))
                    s["tours"] += 1
                    u = m.get("usage") or {}
                    for cle in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
                        s[cle] += u.get(cle, 0) or 0
                    if m.get("model") and m["model"] != "<synthetic>":
                        modeles[m["model"]] += 1
                for b in m.get("content") or []:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "text" and b.get("text", "").strip():
                        dernier_texte = b["text"].strip()
                    if b.get("type") == "tool_use":
                        nom = b.get("name") or "?"
                        noms[b.get("id")] = nom
                        outils[nom] += 1
                        outils_tour.append(nom)
                        if nom == "Skill" and (b.get("input") or {}).get("skill"):
                            skills[b["input"]["skill"]] += 1
            elif d.get("type") == "user":
                contenu = m.get("content")
                for b in contenu if isinstance(contenu, list) else []:
                    if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("is_error"):
                        r = b.get("content")
                        r = r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)
                        nom = noms.get(b.get("tool_use_id"), "?")
                        erreurs[nom] += 1
                        s["refus"] += bool(REFUS.search(r[:400]))
                texte = texte_utilisateur(contenu)
                if not texte:
                    continue
                commande = COMMANDE.search(texte)
                if commande:
                    skills[commande.group(1)] += 1
                    continue
                if texte.startswith(INTERRUPTION):
                    s["interruptions"] += 1
                    interrompu = True
                    continue
                if texte.startswith(COMPACTION):
                    s["compactions"] += 1
                    continue
                origine = (d.get("origin") or {}).get("kind")
                humain = origine == "human" if origine else not d.get("isMeta") and not texte.startswith(NON_HUMAIN)
                if humain and not texte.startswith(BRIEFS):
                    messages.append({"date": quand, "texte": texte[:TEXTE_MAX],
                                     "claude_avant": dernier_texte[-CONTEXTE_MAX:],
                                     "outils_avant": outils_tour[-12:], "apres_interruption": interrompu})
                    dernier_texte, outils_tour, interrompu = "", [], False
    dates = sorted(x for x in dates if x)
    actif = sum(min((b - a).total_seconds(), PAUSE_MAX) for a, b in zip(dates, dates[1:]))
    return {"id": os.path.basename(chemin)[:-6], "projet": os.path.basename(cwd or os.path.dirname(chemin)),
            "actif_min": actif / 60, "faits": s, "outils": outils,
            "erreurs": erreurs, "skills": skills, "modeles": modeles, "messages": messages}


def tableau(titre, entetes, lignes):
    out = ["", f"## {titre}", "", "| " + " | ".join(entetes) + " |", "|" + "---|" * len(entetes)]
    return out + ["| " + " | ".join(str(c) for c in ligne) + " |" for ligne in lignes]


def faits(args):
    fin = (dt.datetime.fromisoformat(args.jusqu).astimezone() + dt.timedelta(days=1)
           if args.jusqu else dt.datetime.now().astimezone())
    limite = fin - dt.timedelta(days=args.jours)
    chemins = [c for c in glob.glob(os.path.join(os.path.expanduser(args.racine), "*", "*.jsonl"))
               if dt.datetime.fromtimestamp(os.path.getmtime(c), dt.timezone.utc) >= limite]
    sessions = []
    for s in map(analyser, chemins):
        s["messages"] = [m for m in s["messages"] if m["date"] and limite <= m["date"] < fin]
        if s["messages"]:
            sessions.append(s)
    total = collections.Counter()
    outils, erreurs, skills, modeles, projets = (collections.Counter() for _ in range(5))
    for s in sessions:
        total.update(s["faits"])
        outils.update(s["outils"])
        erreurs.update(s["erreurs"])
        skills.update(s["skills"])
        modeles.update(s["modeles"])
        projets[s["projet"]] += 1
    heures = sum(s["actif_min"] for s in sessions) / 60
    out = [f"# Faits des sessions sur {args.jours} jours", "",
           f"- Sessions : {len(sessions)}, temps actif : {heures:.1f} h, tours de Claude : {total['tours']}",
           f"- Messages tapés : {sum(len(s['messages']) for s in sessions)}, interruptions : {total['interruptions']}, "
           f"compactions : {total['compactions']}, refus : {total['refus']}",
           f"- Tokens : entrée {total['input_tokens']}, sortie {total['output_tokens']}, "
           f"cache lu {total['cache_read_input_tokens']}, cache écrit {total['cache_creation_input_tokens']}"]
    out += tableau("Outils les plus appelés", ["Outil", "Appels", "Erreurs"],
                   [(o, n, erreurs[o]) for o, n in outils.most_common(15)])
    out += tableau("Skills et commandes déclenchés", ["Skill ou commande", "Fois"], skills.most_common(20))
    out += tableau("Modèles", ["Modèle", "Tours"], modeles.most_common())
    out += tableau("Projets", ["Projet", "Sessions"], projets.most_common(15))
    out += tableau("Sessions les plus lourdes", ["Session", "Projet", "Temps actif (min)", "Interruptions", "Compactions"],
                   [(s["id"][:8], s["projet"], round(s["actif_min"]), s["faits"]["interruptions"], s["faits"]["compactions"])
                    for s in sorted(sessions, key=lambda s: -s["actif_min"])[:10]])
    os.makedirs(os.path.join(args.dossier, "lots"), exist_ok=True)
    for ancien in glob.glob(os.path.join(args.dossier, "lots", "lot-*.jsonl")):
        os.remove(ancien)
    with open(os.path.join(args.dossier, "faits.md"), "w") as f:
        f.write("\n".join(out) + "\n")

    candidats = [{"id": f"{s['id']}:{rang}", "projet": s["projet"], "skills_session": sorted(s["skills"]), **m}
                 for s in sessions for rang, m in enumerate(s["messages"])
                 if rang > 0 and not ACCORDS.match(m["texte"])]
    k = args.lots or max(1, min(8, -(-len(candidats) // 400)))
    for i in range(k):
        with open(os.path.join(args.dossier, "lots", f"lot-{i + 1:02d}.jsonl"), "w") as f:
            for c in candidats[i::k]:
                f.write(json.dumps(c, ensure_ascii=False, default=str) + "\n")
    print(f"{len(sessions)} sessions, {len(candidats)} messages à classer en {k} lots : {args.dossier}")


def synthese(args):
    resultats, invalides, incomplets = [], 0, []
    for lot in sorted(glob.glob(os.path.join(args.dossier, "lots", "lot-[0-9][0-9].jsonl"))):
        attendus = sum(1 for _ in open(lot))
        chemin = lot[:-6] + ".resultats.jsonl"
        lus = 0
        for ligne in open(chemin) if os.path.exists(chemin) else []:
            try:
                r = json.loads(ligne)
            except json.JSONDecodeError:
                r = None
            if isinstance(r, dict) and r.get("id"):
                resultats.append(r)
                lus += 1
            else:
                invalides += 1
        if lus != attendus:
            incomplets.append(f"{os.path.basename(lot)} : {lus} sur {attendus}")
    types = collections.Counter(r.get("type") for r in resultats)
    a_corriger = [r for r in resultats if r.get("type") in ("correction", "frustration", "relance")]
    groupes = collections.defaultdict(list)
    for r in a_corriger:
        groupes[(r.get("cible") or "aucune", r.get("cause") or "autre")].append(r)
    out = [f"# Synthèse du classement : {len(resultats)} messages, {invalides} lignes invalides", ""]
    out += [f"- Lot incomplet, à relancer : {x}" for x in incomplets]
    out += tableau("Types", ["Type", "Messages"], types.most_common())
    out += tableau("Corrections, frustrations et relances par cible et cause",
                   ["Cible", "Cause", "Messages", "Sessions", "Gravité moyenne"],
                   [(c, k, len(g), len({r["id"].split(":")[0] for r in g}),
                     round(sum(int(r.get("gravite") or 0) for r in g) / len(g), 1))
                    for (c, k), g in sorted(groupes.items(), key=lambda kv: -len(kv[1]))])
    out += ["", "## Règles attendues, par groupe", ""]
    for (c, k), g in sorted(groupes.items(), key=lambda kv: -len(kv[1])):
        out.append(f"### {c} / {k}")
        out += [f"- {r.get('regle')} ({r['id']})" for r in g if r.get("regle")]
        out.append("")
    with open(os.path.join(args.dossier, "synthese.md"), "w") as f:
        f.write("\n".join(out) + "\n")
    print(f"{len(resultats)} messages classés, {len(a_corriger)} à corriger, {len(incomplets)} lots incomplets : "
          f"{args.dossier}/synthese.md")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sous = p.add_subparsers(dest="commande", required=True)
    f = sous.add_parser("faits")
    f.add_argument("--jours", type=int, default=30)
    f.add_argument("--dossier", required=True)
    f.add_argument("--jusqu", help="dernier jour inclus, AAAA-MM-JJ (défaut : aujourd'hui)")
    f.add_argument("--lots", type=int, default=0)
    f.add_argument("--racine", default="~/.claude/projects")
    s = sous.add_parser("synthese")
    s.add_argument("--dossier", required=True)
    args = p.parse_args()
    {"faits": faits, "synthese": synthese}[args.commande](args)


if __name__ == "__main__":
    main()
