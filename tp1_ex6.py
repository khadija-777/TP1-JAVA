class Convertisseur:
    # Attribut de classe
    taux_eur_dh = 10.9

    # Méthode statique : euros → dirhams
    @staticmethod
    def vers_dh(euros: float) -> float:
        return euros * Convertisseur.taux_eur_dh

    # Méthode statique optionnelle : dirhams → euros
    @staticmethod
    def vers_eur(dirhams: float) -> float:
        return dirhams / Convertisseur.taux_eur_dh

    # Méthode de classe pour mettre à jour le taux
    @classmethod
    def mettre_a_jour_taux(cls, nv_taux: float):
        cls.taux_eur_dh = nv_taux




if __name__ == "__main__":
    montant = 100
    print("Avant mise à jour :", Convertisseur.vers_dh(montant))

    Convertisseur.mettre_a_jour_taux(11.2)
    print("Après mise à jour  :", Convertisseur.vers_dh(montant))

    # Test vers_eur
    dh = 2240
    print(f"{dh} DH → {Convertisseur.vers_eur(dh):.2f} EUR")
