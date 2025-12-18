from dataclasses import dataclass, asdict
import json
import unittest


@dataclass(frozen=True, slots=True, order=True)
class Film:
    """
    Représente un film du catalogue.
    - Immuable (frozen=True)
    - Optimisé mémoire (slots=True)
    - Comparable par note (order=True)
    """
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        if not isinstance(self.note, (int, float)):
            raise TypeError("La note doit être un nombre.")
        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être comprise entre 0 et 10.")
        if not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")

    def to_json(self) -> str:
        """Retourne la représentation JSON du film."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self) -> bool:
        """Retourne True si le film est sorti avant l'an 2000."""
        return self.annee < 2000

    @staticmethod
    def from_json(json_str: str) -> "Film":
        """Reconstruit un Film à partir d'une chaîne JSON."""
        data = json.loads(json_str)
        return Film(**data)


def films_to_json(films: list[Film]) -> str:
    """Sérialise une liste de films en JSON."""
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)


# =========================
# Tests unitaires
# =========================
class TestFilm(unittest.TestCase):

    def test_creation_valide(self):
        film = Film("Inception", "Christopher Nolan", 2010, 8.8)
        self.assertEqual(film.titre, "Inception")

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film", "Réalisateur", 2020, 15)

    def test_note_type_invalide(self):
        with self.assertRaises(TypeError):
            Film("Film", "Réalisateur", 2020, "excellent")

    def test_est_classique(self):
        film = Film("Matrix", "Wachowski", 1999, 9)
        self.assertTrue(film.est_classique())

    def test_json_serialisation(self):
        film = Film("Avatar", "James Cameron", 2009, 7.8)
        json_data = film.to_json()
        film_reconstruit = Film.from_json(json_data)
        self.assertEqual(film, film_reconstruit)

    def test_comparaison_par_note(self):
        f1 = Film("Film A", "X", 2000, 6.5)
        f2 = Film("Film B", "Y", 2001, 8.0)
        self.assertTrue(f1 < f2)

    def test_liste_films_json(self):
        films = [
            Film("A", "R1", 1995, 7),
            Film("B", "R2", 2005, 8)
        ]
        json_str = films_to_json(films)
        self.assertIn("A", json_str)
        self.assertIn("B", json_str)


# =========================
# Exécution
# =========================
if __name__ == "__main__":
    unittest.main()
