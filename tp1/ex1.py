class CompteurPage:
    total_visites = 0  # Attribut de classe partagé

    def __init__(self, nom_page: str):
        self.nom_page = nom_page
        self.visites = 0  # Attribut d'instance propre à chaque page

    def ajouter_visite(self):
        self.visites += 1
        CompteurPage.total_visites += 1

    def afficher_statistiques(self) -> str:
        return (
            f"Page '{self.nom_page}': {self.visites} visites. "
            f"Total global: {CompteurPage.total_visites}"
        )


if __name__ == "__main__":
    page1 = CompteurPage("Accueil")
    page2 = CompteurPage("Contact")

    page1.ajouter_visite()
    page1.ajouter_visite()
    page2.ajouter_visite()

    print(page1.afficher_statistiques())  # Page 'Accueil': 2 visites. Total global: 3
    print(page2.afficher_statistiques())  # Page 'Contact': 1 visites. Total global: 3
    print(CompteurPage.total_visites)     # 3