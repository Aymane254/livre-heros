from OUTILS.football import demander_choix, changer_club

# grand tournant : l'Arabie saoudite, un grand club (selon la note) ou rester et devenir capitaine.


def page26(gameState: dict) -> int:
    res: int = -2
    choix_possibles: list = ["1", "2"]
    grand_club: tuple = ("", "")       

    print("=== SAISON", gameState["saison"], "- LE GRAND TOURNANT ===")
    print("Vous avez", gameState["age"], "ans et", gameState["note_générale"], "de note. plusieurs chemins s'offrent à vous :")
    print("1 - Un club saoudien de Riyad : 25 millions d'euros par an")
    print("2 - Rester à", gameState["club"], "et devenir un pilier du club")
    if gameState["note_générale"] >= 80:
        grand_club = ("Real Madrid", "Espagne")
    elif gameState["note_générale"] >= 74:
        grand_club = ("Manchester City", "Angleterre")
    if grand_club[0] != "":
        print("3 -", grand_club[0], "veut faire de vous sa nouvelle recrue")
        choix_possibles.append("3")
    
    choix: str = demander_choix("> ", choix_possibles)

    if choix == "1":
        changer_club(gameState, "Riyad FC", "Arabie saoudite")
        res = 27
    elif choix == "2":
        changer_club(gameState, grand_club[0], grand_club[1])
        res = 28
    elif choix == "3":
        gameState["capitaine"] = True
        print("Les supporters de", gameState["club"], "affichent une banderole à votre nom.")
        print("Le coach vous tend le brassard : vous êtes le nouveau capitaine !")
        res = 29

    return res
