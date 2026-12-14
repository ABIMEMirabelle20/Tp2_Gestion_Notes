"""Étapes (step definitions) de la fonctionnalité « Connexion » (exercice 1).

Règle du modèle Page Object : aucune étape n'appelle Selenium directement.
Chaque étape passe par une page objet (PageConnexion ou PageNotes).
"""
from behave import given, when, then

from pages.page_connexion import PageConnexion
from pages.page_notes import PageNotes

EMAIL_VALIDE = "prof@univ.edu"
MOT_DE_PASSE_FAUX = "mauvais-mot-de-passe"


# ----------------------------------------------------------------------
# Étant donné
# ----------------------------------------------------------------------
@given("je suis sur la page de connexion")
def etape_page_connexion(context):
    context.page_connexion = PageConnexion(context.driver)
    context.page_connexion.ouvrir(context.url_app)
    assert context.page_connexion.est_affichee()


# ----------------------------------------------------------------------
# Quand
# ----------------------------------------------------------------------
@when('je me connecte avec l\'e-mail "{email}" et le mot de passe "{mot_de_passe}"')
def etape_se_connecter(context, email, mot_de_passe):
    context.page_connexion.se_connecter(email, mot_de_passe)


# Un paramètre "{...}" ne reconnaît pas une chaîne vide :
# une étape dédiée pour chaque cas de champ vide (astuce du sujet).
@when('je me connecte avec l\'e-mail "" et le mot de passe "{mot_de_passe}"')
def etape_se_connecter_email_vide(context, mot_de_passe):
    context.page_connexion.se_connecter("", mot_de_passe)


@when('je me connecte avec l\'e-mail "{email}" et le mot de passe ""')
def etape_se_connecter_mdp_vide(context, email):
    context.page_connexion.se_connecter(email, "")


@when('je me connecte avec l\'e-mail "" et le mot de passe ""')
def etape_se_connecter_champs_vides(context):
    context.page_connexion.se_connecter("", "")


@when("je me connecte {nombre:d} fois avec un mot de passe incorrect")
def etape_echecs_successifs(context, nombre):
    for _ in range(nombre):
        context.page_connexion.se_connecter(EMAIL_VALIDE, MOT_DE_PASSE_FAUX)


@when("je me déconnecte")
def etape_se_deconnecter(context):
    context.page_notes = PageNotes(context.driver)
    context.page_notes.se_deconnecter()


# ----------------------------------------------------------------------
# Alors
# ----------------------------------------------------------------------
@then("la page de saisie des notes est affichée")
def etape_page_notes_affichee(context):
    context.page_notes = PageNotes(context.driver)
    assert context.page_notes.est_affichee(), "La page des notes n'est pas affichée"


@then("la page de saisie des notes n'est plus affichée")
def etape_page_notes_masquee(context):
    page_notes = PageNotes(context.driver)
    assert not page_notes.est_affichee(), "La page des notes est toujours affichée"


@then("la page de connexion est affichée")
def etape_page_connexion_affichee(context):
    assert context.page_connexion.est_affichee(), "La page de connexion n'est pas affichée"


@then('le message de connexion est "{message}"')
def etape_message_connexion(context, message):
    obtenu = context.page_connexion.message()
    assert obtenu == message, f'Message attendu : "{message}" ; obtenu : "{obtenu}"'


@then("le bouton de connexion est désactivé")
def etape_bouton_desactive(context):
    assert not context.page_connexion.bouton_connexion_actif(), \
        "Le bouton « Se connecter » est encore actif"


@then("le bouton de connexion est actif")
def etape_bouton_actif(context):
    assert context.page_connexion.bouton_connexion_actif(), \
        "Le bouton « Se connecter » est désactivé"


@then('je vois "{texte}"')
def etape_je_vois(context, texte):
    assert texte in context.driver.page_source, f"Texte introuvable : {texte}"
