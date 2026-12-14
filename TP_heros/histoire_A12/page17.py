from ASCII.ascii_trophee import ascii_trophee
from OUTILS.football import enregistrer_saison, afficher_carriere, ajouter_trophee
#  fin de la saison 2 : bilan de la saison, et titre de champion si la note est haute.

def page17(gameState: dict) -> int:
    res: int = -2

    print("=== FIN DE LA SAISON", gameState["saison"], "===")
    if gameState["note_générale"] >= 74:
        ascii_trophee()
        print(gameState["club"], "termine premier du championnat !")
        ajouter_trophee(gameState, "Champion " + gameState["ligue"] + " avec " + gameState["club"])
    elif gameState["note_générale"] >= 68:
        print(gameState["club"], "termine sur le podium.")
    else:
        print(gameState["club"], "termine en milieu de tableau.")
    enregistrer_saison(gameState)
    afficher_carriere(gameState)
    res = 18

    return res
