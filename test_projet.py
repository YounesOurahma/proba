from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import pandas as pd
from src.donnees import generer, lire
from src.probabilites import poisson_absences, normale


class TestProjet(unittest.TestCase):
    def test_nettoyage(self):
        with TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            fichier = dossier / "test.csv"
            generer(fichier, 10)
            df = pd.read_csv(fichier)
            df.loc[0, "note"] = 25
            df.loc[1, "absences"] = -1
            df.loc[2, "revision_h"] = float("nan")
            df.loc[3, "reussite"] = "Inconnu"
            df.to_csv(fichier, index=False)
            propre, rejets = lire(fichier, dossier)
            self.assertEqual((len(propre), rejets), (6, 4))

    def test_poisson(self):
        tableau = poisson_absences(pd.Series([0, 1, 5, 7]))
        self.assertAlmostEqual(tableau.theorie.sum(), 1)
        self.assertEqual(tableau.observe.iloc[-1], 0.5)

    def test_notes_constantes(self):
        self.assertIsNone(normale(pd.Series([10, 10, 10]))[0])
