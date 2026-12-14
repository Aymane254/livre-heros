from ASCII.ascii_stade import ascii_stade
from OUTILS.football import demander_choix, chance, ajouter_action

#  finale de Ligue des champions divisé en trois moment du match il faut trouver la bonne réponse au moins 2 fois sur 3 pour gagner

def page35(gameState: dict) -> int:
    res: int = -2
    buts_equipe: int = 0
    buts_adverses: int = 1             
    competition: str = "Ligue des champions"
    moments: list = [
        [23, "Corner pour vous. Vous vous placez au premier poteau (1) ou au second (2) ?"],
        [58, "Contre-attaque adverse. Vous faites faute (1) ou vous suivez votre joueur (2) ?"],
        [87, "Coup franc à 20 mètres. Vous tirez (1) ou vous laissez le jeune tirer (2) ?"],
    ]

    if gameState["poste"] == "gardien":
        moments = [
            [23, "Centre adverse. Vous sortez du but (1) ou vous restez sur votre ligne (2) ?"],
            [58, "Penalty pour l'adversaire. Vous plongez à gauche (1) ou à droite (2) ?"],
            [87, "Ballon dans vos gants. Relance rapide à la main (1) ou long dégagement (2) ?"],
        ]
    if gameState["ligue"] == "Arabie saoudite":
        competition = "Ligue des champions d'Asie"
    ascii_stade()
    print("FINALE DE LA", competition.upper(), "! Votre équipe est menée 1-0.")
    for moment in moments:
        print(str(moment[0]) + "e minute :", moment[1])
        bonne_reponse: str = "1"
        if chance(50):
            bonne_reponse = "2"
        choix: str = demander_choix("> ", ["1", "2"])
        if choix == bonne_reponse:
            buts_equipe = buts_equipe + 1
            print("Excellent choix : l'action finit en but pour votre équipe !")
        elif gameState["role"] == "mentor" and moment[0] == 87:
            if chance(50):
                buts_equipe = buts_equipe + 1
                print("Le jeune marque ! Il court vous sauter dans les bras.")
            else:
                print("Le jeune tire sur le mur.")
        else:
            print("Mauvais choix, l'action ne donne rien.")
        print("Score :", buts_equipe, "-", buts_adverses)

    gameState["matchs_saison"] = gameState["matchs_saison"] + 1
    gameState["competition"] = competition
    if buts_equipe > buts_adverses:
        ajouter_action(gameState, 1)
        res = 36
    else:
        print("Défaite en finale. Vous allez féliciter les vainqueurs un par un.")
        res = 37

    return res