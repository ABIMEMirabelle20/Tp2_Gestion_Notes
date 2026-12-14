# language: fr
Fonctionnalité: Saisie d'un élément constitutif (EC)
  En tant qu'enseignant
  Je veux saisir les notes des EC d'une UE
  Afin d'obtenir les résultats de l'UE

  Contexte:
    Étant donné que je suis connecté en tant qu'enseignant

  Scénario: État initial sans aucun EC
    Alors le tableau des EC est vide
    Et la moyenne, la mention et la décision affichent "—"

  Scénario: Ajout d'un EC valide
    Quand j'ajoute l'EC "Analyse" avec le coefficient "2" et la note "14"
    Alors le tableau des EC contient :
      | nom     | coefficient | note |
      | Analyse | 2           | 14   |

  Plan du scénario: Note décimale acceptée avec "<saisie>"
    Quand j'ajoute l'EC "Algèbre" avec le coefficient "1" et la note "<saisie>"
    Alors le tableau des EC contient :
      | nom     | coefficient | note |
      | Algèbre | 1           | 12,5 |

    Exemples:
      | saisie |
      | 12,5   |
      | 12.5   |

  Plan du scénario: Bornes acceptées pour la note <note> et le coefficient <coef>
    Quand j'ajoute l'EC "Analyse" avec le coefficient "<coef>" et la note "<note>"
    Alors le tableau des EC contient :
      | nom     | coefficient | note   |
      | Analyse | <coef>      | <note> |

    Exemples:
      | coef | note |
      | 1    | 0    |
      | 10   | 20   |

  Plan du scénario: Note refusée "<note>"
    Quand j'ajoute l'EC "Analyse" avec le coefficient "2" et la note "<note>"
    Alors le message d'erreur est "Note invalide"
    Et le tableau des EC est vide

    Exemples:
      | note  |
      | -1    |
      | -0,5  |
      | 20,5  |
      | 21    |
      | abc   |
      | 12abc |
      | abc12 |

  Plan du scénario: Coefficient refusé "<coef>"
    Quand j'ajoute l'EC "Analyse" avec le coefficient "<coef>" et la note "12"
    Alors le message d'erreur est "Coefficient invalide"
    Et le tableau des EC est vide

    Exemples:
      | coef |
      | 0    |
      | 11   |
      | -1   |
      | 2,5  |
      | abc  |

  Scénario: Le nom de l'EC est obligatoire
    Quand j'ajoute un EC sans nom avec le coefficient "2" et la note "12"
    Alors le message d'erreur est "Le nom de l'EC est obligatoire"
    Et le tableau des EC est vide

  Scénario: Le nom est vérifié avant le coefficient et la note
    Quand j'ajoute un EC sans nom avec le coefficient "0" et la note "abc"
    Alors le message d'erreur est "Le nom de l'EC est obligatoire"

  Scénario: Le coefficient est vérifié avant la note
    Quand j'ajoute l'EC "Analyse" avec le coefficient "0" et la note "abc"
    Alors le message d'erreur est "Coefficient invalide"
