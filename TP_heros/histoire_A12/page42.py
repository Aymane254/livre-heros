from ASCII.ascii_trophee import ascii_trophee
from OUTILS.football import afficher_carriere, afficher_fiche


def page42(gameState: dict) -> int:
    res: int = -2
    score_legende: int = 0

    ascii_trophee()
    print("===============================================")
    print("   LA CARRIÈRE DE", gameState["nom"].upper())
    print("===============================================")
    afficher_fiche(gameState)
    print("Reconversion :", gameState["reconversion"])
    print("Clubs :")
    for club in gameState["historique_clubs"]:
        print("  -", club)
    afficher_carriere(gameState)
    print("Trophées :")
    if len(gameState["trophees"]) == 0:
        print("  aucun... mais une belle carrière quand même")
    for trophee in gameState["trophees"]:
        print("  *", trophee)

    # score de légende : un arrêt vaut moins qu'un but, car un gardien en fait beaucoup plus
    score_legende = gameState["buts"] * 2 + gameState["arrets"] // 4
    score_legende = score_legende + len(gameState["trophees"]) * 50 + gameState["reputation"]
    print("SCORE DE LÉGENDE :", score_legende)
    if score_legende >= 500:
        print("Vous êtes une LÉGENDE du football. On parlera de vous dans 50 ans.")
    elif score_legende >= 300:
        print("Une très grande carrière. Votre maillot est dans le musée du club.")
    else:
        print("Une carrière honnête de footballeur professionnel. Beaucoup en rêvent.")
    print("FIN - Merci d'avoir joué !")
    res = 0

    return res
