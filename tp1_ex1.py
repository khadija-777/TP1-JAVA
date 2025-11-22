class CompteurPage:
    # Attribut de classe
    total_visites = 0

    def __init__(self, url: str):
        self.url = url
        CompteurPage.total_visites += 1

        # Extension
        self.visites_par_page = 0

    def afficher_stats(self) -> str:
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"

    def enregistrer_lecture(self):
        self.visites_par_page += 1




p1 = CompteurPage("https://example.com/")
p2 = CompteurPage("https://example.com/blog")
p3 = CompteurPage("https://example.com/contact")

for p in (p1, p2, p3):
    print(p.afficher_stats())

print("Total final =", CompteurPage.total_visites)

# Extension demonstration
p1.enregistrer_lecture()
p1.enregistrer_lecture()
p3.enregistrer_lecture()

print("p1 visites_par_page =", p1.visites_par_page)
print("p2 visites_par_page =", p2.visites_par_page)
print("p3 visites_par_page =", p3.visites_par_page)
