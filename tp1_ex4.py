from math import pi

class Cercle:
    def __init__(self, rayon: float):
        self._rayon = None
        self.rayon = rayon  # use setter for validation

    # Propriété rayon avec contrôle
    @property
    def rayon(self):
        return self._rayon

    @rayon.setter
    def rayon(self, valeur):
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif")
        self._rayon = valeur

    # Propriété calculée perimetre
    @property
    def perimetre(self):
        return 2 * pi * self._rayon

    # Propriété calculée surface
    @property
    def surface(self):
        return pi * self._rayon ** 2

    # Méthode optionnelle : agrandir de p %
    def agrandir(self, pourcentage: float):
        if pourcentage < 0:
            raise ValueError("Le pourcentage doit être positif")
        self._rayon *= 1 + pourcentage / 100




if __name__ == "__main__":
    c = Cercle(3)
    print(f"Rayon : {c.rayon}")
    print(f"Périmètre : {c.perimetre:.2f}")  # 2πr
    print(f"Surface : {c.surface:.2f}")      # πr²

    # Tester l'exception
    try:
        c.rayon = -5
    except ValueError as e:
        print("Erreur capturée :", e)

    # Tester agrandir
    c.agrandir(50)  # augmenter le rayon de 50%
    print(f"Nouveau rayon après agrandir 50% : {c.rayon}")
    print(f"Nouveau périmètre : {c.perimetre:.2f}")
    print(f"Nouvelle surface : {c.surface:.2f}")
