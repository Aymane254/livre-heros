from OUTILS.football import demander_choix

# à Lyon, la concurrence fait baisser la note du joueur et Nancy lui propose un prêt d'une saison.
def page2(gameState: dict) -> int:
    res: int = -2

    print("Il y a trop de concurrence dans ce grand club, vous avez besoin de temps de jeu.")

    gameState["note_générale"] = 62
    print("Votre note est malheureusement descendue à", gameState["note_générale"],"\n")
    print("Un club aimerait vous avoir en prêt pour une saison : Nancy","\n")
    print("1 - accepter   2 - refuser")
    pret: str = demander_choix("> ", ["1", "2"])

    if pret == "1":
        res = 4
    elif pret == "2":
        res = 5

    return res
2