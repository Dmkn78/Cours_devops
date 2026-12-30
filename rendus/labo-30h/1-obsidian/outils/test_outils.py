import json
from datetime import date
from pathlib import Path
import shutil
import tempfile
import unittest
from verifier_coffre import verifier
from revision_du_jour import charger, dues, noter, sauver, simulation
from nouvelle_erreur import creer

COFFRE=Path(__file__).resolve().parents[1]/"coffre"
class Outils(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/"coffre"
        shutil.copytree(COFFRE,self.root)
    def test_coffre_correct(self):
        self.assertEqual(verifier(self.root),[])
    def test_coffre_faux(self):
        p=next((self.root/"notions").glob("*.md"))
        p.write_text(p.read_text().replace("source:","source_absente:")+"\n"+"mot "*151+" [[absente]]")
        (self.root/"orpheline.md").write_text("# Orpheline")
        (self.root/"double").mkdir()
        shutil.copy(p,self.root/"double"/p.name)
        (self.root/"cartes/bad.canvas").write_text('{"nodes":[],"edges":[{"id":"e","fromNode":"x","toNode":"y"}]}')
        (self.root/"tableaux/bad.base").write_text("views: [")
        erreurs="\n".join(verifier(self.root))
        for mot in ("lien cassé","aucun lien entrant","source manquante",">150 mots","Nom doublon","Canvas invalide","Base YAML illisible"):
            self.assertIn(mot,erreurs)
    def test_alias_et_titre(self):
        p=self.root/"Accueil.md"
        p.write_text(p.read_text()+"\n[[Parcours|alias]] [[Parcours#Parcours]]\n")
        # Choisir un titre réellement présent dans la note cible.
        t=next(l[2:] for l in (self.root/"projets/Parcours.md").read_text().splitlines() if l.startswith("# "))
        p.write_text(p.read_text().replace("#Parcours]]","#"+t+"]]"))
        self.assertEqual(verifier(self.root),[])
        p.write_text(p.read_text()+"\n[[Parcours#Titre absent]]")
        self.assertTrue(any("titre absent" in e for e in verifier(self.root)))
    def test_revision(self):
        path=Path(self.tmp.name)/"etat.json"; j=date(2027,1,1)
        etat=charger(path,["a","b"],j)
        self.assertEqual(dues(etat,["a","b"],j),["a","b"])
        noter(etat,"a",True,j); noter(etat,"b",False,j)
        self.assertEqual(etat["a"],{"boite":2,"due":"2027-01-04"})
        self.assertEqual(etat["b"],{"boite":1,"due":"2027-01-02"})
        sauver(path,etat);self.assertEqual(charger(path,["a","b"],j),etat)
        self.assertEqual(simulation(),simulation())
        self.assertEqual(len(simulation()),60)
        self.assertTrue(all(t<=10 and r==d-t for _,d,t,r in simulation()))
    def test_etat_faux(self):
        path=Path(self.tmp.name)/"etat.json"
        path.write_text('{"a":{"boite":0,"due":"2027-01-01"}}')
        with self.assertRaisesRegex(ValueError,"boîte invalide"):
            charger(path,["a"],date(2027,1,1))
    def test_erreur(self):
        p=creer(self.root,"Prix absent","KeyError: 'prix'","clé absente","tester la clé")
        self.assertTrue(p.exists())
        self.assertEqual(verifier(self.root),[])
        with self.assertRaises(FileExistsError):creer(self.root,"Prix absent","m","c","r")
        with self.assertRaises(ValueError):creer(self.root,"../secret","m","c","r")
if __name__=="__main__":unittest.main()
