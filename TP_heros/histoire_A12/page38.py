from OUTILS.football import changer_club, jouer_match, enregistrer_saison, modifier_reputation, ajouter_trophee

#  le joueur fait ses adieux à son premier club lors d'un dernier match.

def page38(gameState: dict) -> int:
    res: int = -2
    score: tuple = (0, 0)
    premier_club: str = gameState["historique_clubs"][0]
    ligues: dict = {"Lyon": "Ligue 1", "Guingamp": "Ligue 2"}

    changer_club(gameState, premier_club, ligues[premier_club])
    modifier_reputation(gameState, +15)
    print("Le retour de l'enfant prodige ! Le stade est plein pour votre dernier match.")
    score = jouer_match(gameState, gameState["club"], "Nantes", 70, 0)
    if score[0] > score[1]:
        print("Une victoire pour finir. À la 85e minute, tout le stade se lève pour vous applaudir.")
        if premier_club == "Guingamp":
            ajouter_trophee(gameState, "Montée en Ligue 1 avec Guingamp")
    else:
        print("Le résultat n'a pas d'importance : les supporters chantent votre nom.")
    enregistrer_saison(gameState)
    res = 41

    return res
