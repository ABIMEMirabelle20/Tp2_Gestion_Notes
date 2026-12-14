"""Étapes (step definitions) de la fonctionnalité « Saisie d'un EC »."""
from behave import given, when, then

from pages.page_connexion import PageConnexion
from pages.page_notes import PageNotes


@given("je suis connecté en tant qu'enseignant")
def etape_connecte(context):
    context.page_connexion = PageConnexion(context.driver)
    context.page_connexion.ouvrir(context.url_app)
    context.page_connexion.se_connecter("prof@univ.edu", "Prof2026!")
    context.page_notes = PageNotes(context.driver)
    assert context.page_notes.est_affichee(), "La page des notes n'est pas affichée"


@when('j\'ajoute l\'EC "{nom}" avec le coefficient "{coef}" et la note "{note}"')
def etape_ajouter_ec(context, nom, coef, note):
    context.page_notes.ajouter_ec(nom, coef, note)


# Étape dédiée : un paramètre "{nom}" ne reconnaît pas une chaîne vide
@when('j\'ajoute un EC sans nom avec le coefficient "{coef}" et la note "{note}"')
def etape_ajouter_ec_sans_nom(context, coef, note):
    context.page_notes.ajouter_ec("", coef, note)


@then("le tableau des EC contient :")
def etape_tableau_contient(context):
    attendu = [{"nom": l["nom"], "coef": l["coefficient"], "note": l["note"]}
               for l in context.table]
    obtenu = context.page_notes.lignes()
    assert obtenu == attendu, f"Attendu : {attendu} ; obtenu : {obtenu}"


@then("le tableau des EC est vide")
def etape_tableau_vide(context):
    obtenu = context.page_notes.lignes()
    assert obtenu == [], f"Le tableau devrait être vide ; obtenu : {obtenu}"


@then('le message d\'erreur est "{message}"')
def etape_message_erreur(context, message):
    obtenu = context.page_notes.message_erreur()
    assert obtenu == message, f"Attendu : « {message} » ; obtenu : « {obtenu} »"


@then('la moyenne, la mention et la décision affichent "{valeur}"')
def etape_resultats(context, valeur):
    page = context.page_notes
    obtenu = (page.moyenne(), page.mention(), page.decision())
    assert obtenu == (valeur,) * 3, f"Obtenu : {obtenu}"
