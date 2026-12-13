"""Page objet : la page de saisie des notes de GestNotes Web.

Certaines méthodes sont à compléter (voir le sujet du TP, exercice 2).
"""
from selenium.webdriver.common.by import By


class PageNotes:
    VUE = (By.ID, "vue-notes")
    UTILISATEUR = (By.ID, "utilisateur-connecte")
    BOUTON_DECONNEXION = (By.ID, "btn-deconnexion")
    CHAMP_NOM = (By.ID, "ec-nom")
    CHAMP_COEF = (By.ID, "ec-coef")
    CHAMP_NOTE = (By.ID, "ec-note")
    BOUTON_AJOUTER = (By.ID, "btn-ajouter")
    MESSAGE = (By.ID, "message-ec")
    LIGNES = (By.CSS_SELECTOR, "#table-ec tbody tr")
    MOYENNE = (By.ID, "moyenne")
    MENTION = (By.ID, "mention")
    DECISION = (By.ID, "decision")

    def __init__(self, driver):
        self.driver = driver

    def est_affichee(self):
        return self.driver.find_element(*self.VUE).is_displayed()

    def utilisateur(self):
        return self.driver.find_element(*self.UTILISATEUR).text

    def ajouter_ec(self, nom, coefficient, note):
        for locator, valeur in ((self.CHAMP_NOM, nom),
                                (self.CHAMP_COEF, coefficient),
                                (self.CHAMP_NOTE, note)):
            champ = self.driver.find_element(*locator)
            champ.clear()
            champ.send_keys(str(valeur))
        self.driver.find_element(*self.BOUTON_AJOUTER).click()

    def moyenne(self):
        return self.driver.find_element(*self.MOYENNE).text

       # ------------------------------------------------------------------
    # Méthodes complétées (exercice 2)
    # ------------------------------------------------------------------
    def mention(self):
        """Renvoie le texte de la mention affichée."""
        return self.driver.find_element(*self.MENTION).text

    def decision(self):
        """Renvoie le texte de la décision (« UE validée » ou « UE non validée »)."""
        return self.driver.find_element(*self.DECISION).text

    def message_erreur(self):
        """Renvoie le message d'erreur affiché sous le formulaire de saisie."""
        return self.driver.find_element(*self.MESSAGE).text

    def lignes(self):
        """Renvoie la liste des EC du tableau, sous forme de dictionnaires
        {"nom": ..., "coef": ..., "note": ...} (textes affichés)."""
        resultat = []
        for ligne in self.driver.find_elements(*self.LIGNES):
            resultat.append({
                "nom": ligne.find_element(By.CSS_SELECTOR, "td.nom").text,
                "coef": ligne.find_element(By.CSS_SELECTOR, "td.coef").text,
                "note": ligne.find_element(By.CSS_SELECTOR, "td.note").text,
            })
        return resultat

    def supprimer_ec(self, nom):
        """Clique sur le bouton « Supprimer » de la ligne de l'EC `nom`."""
        for ligne in self.driver.find_elements(*self.LIGNES):
            if ligne.find_element(By.CSS_SELECTOR, "td.nom").text == nom:
                ligne.find_element(By.CSS_SELECTOR, "button.supprimer").click()
                return
        raise AssertionError(f"Aucune ligne pour l'EC « {nom} » dans le tableau")

    def se_deconnecter(self):
        """Clique sur « Se déconnecter »."""
        self.driver.find_element(*self.BOUTON_DECONNEXION).click()