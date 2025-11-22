class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self) -> float:
        return self.prix_ht * self.stock

    def __str__(self) -> str:
        return f"Réf {self.reference} — {self.designation} : {self.stock} unités à {self.prix_ht} € HT"

    def approvisionner(self, qte: int):
        self.stock += qte
        with open("mouvements.log", "a", encoding="utf-8") as f:
            f.write(f"Approvisionnement {qte} unités — Article {self.reference}\n")




a1 = Article("A001", "Clavier mécanique", 45.0, 10)
a2 = Article("A002", "Souris gaming", 30.0, 25)
a3 = Article("A003", "Casque audio", 70.0, 8)

articles = (a1, a2, a3)

for a in articles:
    print(a)

total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")

a1.approvisionner(5)
a3.approvisionner(2)
