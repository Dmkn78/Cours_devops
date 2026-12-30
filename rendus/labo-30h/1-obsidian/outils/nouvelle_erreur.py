"""Créer une erreur dans une copie locale du coffre, sans aucun push."""
from datetime import date
from pathlib import Path
import argparse
import re
import yaml
def creer(coffre,titre,message,cause,reparation):
    if not all(s.strip() for s in (titre,message,cause,reparation)):
        raise ValueError("Les quatre réponses doivent être non vides.")
    if "\n" in titre or re.search(r"[\\/:*?\"<>|#\[\]]",titre):
        raise ValueError("Titre ambigu, utiliser des lettres, chiffres et espaces.")
    nom="Erreur-"+titre.strip()
    p=coffre/"erreurs"/(nom+".md");index=coffre/"projets/Parcours.md"
    if not index.is_file():raise ValueError("Parcours.md absent ; utiliser une copie du coffre.")
    md=coffre/"erreurs"
    if any(x.stem.casefold()==nom.casefold() for x in md.glob("*.md")):
        raise FileExistsError("Erreur déjà présente : "+nom)
    props={"type":"erreur","domaine":"autre","source":"observation locale (à confirmer)","verifie_le":date.today().isoformat(),"statut":"a_revoir"}
    p.write_text("---\n"+yaml.safe_dump(props,allow_unicode=True,sort_keys=False)+"---\n# "+titre+"\n\n**Commande et résultat déclarés :**\n\n```text\n"+message+"\n```\n\n**Cause :** "+cause+"\n\n**Réparation :** "+reparation+"\n\nRetour : [[Parcours]].\n",encoding="utf-8")
    with index.open("a",encoding="utf-8") as f:f.write("\n- [["+nom+"]]\n")
    return p
def main():
    p=argparse.ArgumentParser()
    p.add_argument("coffre",type=Path,help="copie locale et privée du coffre")
    args=p.parse_args()
    print("Ne saisis ni donnée personnelle ni secret destiné à un dépôt public.")
    vals=[input(q) for q in ["Titre : ","Commande et message exact : ","Cause : ","Réparation : "]]
    print(creer(args.coffre,*vals).name)
if __name__=="__main__":
    main()
