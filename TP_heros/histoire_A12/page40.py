from OUTILS.football import demander_choix, changer_club, infos_origine, saison_rapide, modifier_reputation, ajouter_trophee

#   le joueur finit sa carrière dans le club du pays de ses origines.


def page40(gameState: dict) -> int:
    res: int = -2
    club_pays: tuple = infos_origine(gameState["origine"])["club_pays"]   

    changer_club(gameState, club_pays[0], club_pays[1])
    if gameState["origine"] == "France":
        print("Vous revenez jouer dans le club amateur de votre quartier, là où tout a commencé.")
    else:
        print("Retour aux sources : tout le", gameState["origine"], "attend votre premier match à", club_pays[0] + ".")
    print("Que voulez-vous apporter au club ?")
    print("1 - Un titre, pour rendre ce qu'on vous a donné")
    print("2 - Votre expérience, en conseillant les jeunes")
    choix: str = demander_choix("> ", ["1", "2"])

    if choix == "1":
        saison_rapide(gameState, 30)
        ajouter_trophee(gameState, "Champion avec " + club_pays[0])
        modifier_reputation(gameState, +10)
        res = 41
    elif choix == "2":
        saison_rapide(gameState, 20)
        print("Trois jeunes du club signent pro grâce à vos conseils.")
        modifier_reputation(gameState, +15)
        res = 41

    return res
