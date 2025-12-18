from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True, order=True)
class Livre:
    """
    Classe représentant un livre du catalogue.
    - Immuable (frozen=True)
    - Optimisée mémoire (slots=True)
    - Comparable (order=True, comparaison par ordre des attributs)
    """
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        """
        Sérialise l'objet Livre en chaîne JSON.
        """
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        """
        Retourne un NOUVEL objet Livre avec un prix réduit,
        sans modifier l'objet original.
        """
        if prix_reduit < 0:
            raise ValueError("Le prix réduit doit être positif.")

        return Livre(
            titre=self.titre,
            auteur=self.auteur,
            annee=self.annee,
            prix=prix_reduit
        )

    @staticmethod
    def from_json(json_str: str) -> "Livre":
        """
        Reconstruit un objet Livre à partir d'une chaîne JSON.
        """
        data = json.loads(json_str)
        return Livre(**data)


# =========================
# Exemple d’utilisation
# =========================
if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    # Promotion (nouvel objet)
    livre_promo = livre.promo(7.50)
    print(livre_promo.to_json())

    # Chargement depuis JSON
    json_data = livre.to_json()
    livre_charge = Livre.from_json(json_data)
    print(livre_charge)

    # Comparaison par prix
    livre2 = Livre("Animal Farm", "George Orwell", 1945, 8.50)
    print(livre2 < livre)  # True car 8.50 < 9.90
