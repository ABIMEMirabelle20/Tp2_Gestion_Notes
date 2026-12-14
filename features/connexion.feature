# language: fr
Fonctionnalité: Connexion d'un enseignant
  En tant qu'enseignant
  Je veux me connecter à GestNotes Web
  Afin de saisir les notes de mes étudiants

  # Cahier des charges F1 : compte de test prof@univ.edu / Prof2026!
  # 3 échecs consécutifs bloquent le compte ; une connexion réussie remet le compteur à zéro.

  Contexte:
    Étant donné que je suis sur la page de connexion

  Scénario: Connexion réussie avec des identifiants valides
    Quand je me connecte avec l'e-mail "prof@univ.edu" et le mot de passe "Prof2026!"
    Alors la page de saisie des notes est affichée
    Et je vois "Connecté : prof@univ.edu"

  Scénario: Mot de passe incorrect
    Quand je me connecte avec l'e-mail "prof@univ.edu" et le mot de passe "faux"
    Alors le message de connexion est "Identifiants incorrects"
    Et la page de connexion est affichée

  Plan du scénario: Champs obligatoires non remplis
    Quand je me connecte avec l'e-mail "<email>" et le mot de passe "<mot_de_passe>"
    Alors le message de connexion est "Veuillez remplir tous les champs"
    Et la page de connexion est affichée

    Exemples:
      | cas                   | email         | mot_de_passe |
      | e-mail vide           |               | Prof2026!    |
      | mot de passe vide     | prof@univ.edu |              |
      | les deux champs vides |               |              |

  Scénario: Blocage du compte après 3 échecs consécutifs
    Quand je me connecte 3 fois avec un mot de passe incorrect
    Alors le message de connexion est "Compte bloqué pendant 15 minutes"
    Et le bouton de connexion est désactivé

  Scénario: Deux échecs suivis d'une connexion réussie
    Quand je me connecte 2 fois avec un mot de passe incorrect
    Et je me connecte avec l'e-mail "prof@univ.edu" et le mot de passe "Prof2026!"
    Alors la page de saisie des notes est affichée
    Et je vois "Connecté : prof@univ.edu"

  Scénario: Une connexion réussie remet le compteur d'échecs à zéro
    Quand je me connecte 2 fois avec un mot de passe incorrect
    Et je me connecte avec l'e-mail "prof@univ.edu" et le mot de passe "Prof2026!"
    Et je me déconnecte
    Et je me connecte 1 fois avec un mot de passe incorrect
    Alors le message de connexion est "Identifiants incorrects"
    Et le bouton de connexion est actif

  Scénario: Déconnexion
    Quand je me connecte avec l'e-mail "prof@univ.edu" et le mot de passe "Prof2026!"
    Et je me déconnecte
    Alors la page de connexion est affichée
    Et la page de saisie des notes n'est plus affichée
