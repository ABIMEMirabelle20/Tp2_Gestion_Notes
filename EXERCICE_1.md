# Exercice 1 – Scénarios de connexion (F1)

Réalisé par : Edison AHOUANTCHEDE

## Fichiers modifiés

| Fichier | Contenu |
|---|---|
| `features/connexion.feature` | 7 scénarios Gherkin (dont 1 Plan du scénario à 3 exemples) |
| `features/steps/connexion_steps.py` | étapes Python correspondantes (aucun appel Selenium direct) |
| `pages/page_notes.py` | méthode `se_deconnecter()` (nécessaire au scénario de déconnexion) |

## Scénarios

1. Connexion réussie (exemple fourni)
2. Mot de passe incorrect
3. Champs obligatoires – Plan du scénario : e-mail vide, mot de passe vide, les deux vides
4. Blocage du compte après 3 échecs consécutifs (message + bouton désactivé)
5. Deux échecs suivis d'une connexion réussie : le compte n'est pas bloqué
6. Une connexion réussie remet le compteur d'échecs à zéro
7. Déconnexion

## Lancer

```
pip install -r requirements.txt
behave features/connexion.feature
```

## Résultat obtenu

8 scénarios réussis, 1 en échec : **Blocage du compte après 3 échecs consécutifs**.

### Anomalie révélée – ANO-F1-01

- **Scénario qui échoue** : Blocage du compte après 3 échecs consécutifs
- **Règle non respectée (F1)** : après 3 échecs consécutifs, le compte est bloqué
  (« Compte bloqué pendant 15 minutes ») et le bouton « Se connecter » est désactivé.
- **Résultat attendu** : au 3e échec, message « Compte bloqué pendant 15 minutes », bouton désactivé.
- **Résultat obtenu** : au 3e échec, message « Identifiants incorrects », bouton actif.
  Le blocage n'arrive qu'au 4e échec.
- **Sévérité** : majeure (sécurité : un essai de mot de passe de plus que prévu)
- **Preuve** : `captures/Blocage_du_compte_après_3_échecs_consécutifs.png`
