"""Reproduit uniquement des erreurs locales, dans un répertoire temporaire."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

def main():
    out = {}
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               LC_ALL="C", GIT_TERMINAL_PROMPT="0")
    def run(args, cwd, ok=True):
        p = subprocess.run(args, cwd=cwd, env=env, text=True, capture_output=True)
        if ok and p.returncode:
            raise RuntimeError(p.stderr or p.stdout)
        return p
    def fail(key, args, cwd):
        p = run(args, cwd, False)
        if p.returncode == 0:
            raise RuntimeError(f"Le cas {key} aurait dû échouer.")
        # Les noms de chemins temporaires et identité de la machine ne sont pas publiés.
        text = (p.stdout + p.stderr).replace(str(cwd), "<dossier-test>")
        lines = [line for line in text.splitlines() if line.strip()]
        out[key] = {"commande":" ".join(args), "code":p.returncode,"message":"\n".join(lines[-5:])}
    with tempfile.TemporaryDirectory(prefix="labo-erreurs-") as tmp:
        root = Path(tmp)
        fail("E01", ["git", "status"], root)
        run(["git", "init", "-b", "base"], root)
        run(["git", "config", "user.name", "Labo fictif"], root)
        run(["git", "config", "user.email", "labo@example.invalid"], root)
        (root/"taux.txt").write_text("0.02\n")
        fail("E02", ["git", "add", "absent.txt"], root)
        run(["git", "add", "taux.txt"], root)
        run(["git", "commit", "-m", "depart"], root)
        fail("E03", ["git", "commit", "-m", "vide"], root)
        fail("E04", ["git", "switch", "inconnue"], root)
        fail("E05", ["git", "restore", "absent.txt"], root)
        run(["git", "switch", "-c", "scenario"], root)
        (root/"taux.txt").write_text("0.03\n")
        run(["git", "commit", "-am", "scenario"], root)
        run(["git", "switch", "base"], root)
        (root/"taux.txt").write_text("0.05\n")
        run(["git", "commit", "-am", "base"], root)
        fail("E06", ["git", "merge", "scenario"], root)
        run(["git", "merge", "--abort"], root)
        fail("E07", ["git", "revert", "inconnu"], root)
        fail("E08", ["git", "fetch", "./depot-inexistant"], root)
        for key, code in {
            "E09":"print((100",
            "E10":"print(prix)",
            "E11":"print('100' + 5)",
            "E12":"print({'EUR': 100}['USD'])",
            "E13":"print(100/0)",
            "E14":"print([100,101][2])",
            "E15":"open('absent.csv')",
            "E16":"import module_inexistant_labo",
        }.items():
            fail(key, ["python3.12", "-c", code], root)
        (root/"test_pricer.py").write_text("import unittest\nclass Test(unittest.TestCase):\n    def test_prix(self):\n        self.assertAlmostEqual(95, 100 / 1.05)\n")
        fail("E17", ["python3.12", "-m", "unittest", "-q"], root)
        fail("E18", ["sh","-c","commande_absente_labo"], root)
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
