import random
from OUTILS.football import demander_choix, chance


def position_zone(cage: list, zone: str) -> tuple:
    res: tuple = (0, 0)
    for l in range(len(cage)):
        for c in range(len(cage[0])):
            if cage[l][c] == zone:
                res = (l, c)
    return res


def action_penalty(gameState: dict, cage: list) -> bool:
    res: bool = False
    for ligne in cage:
        print("|", ligne[0], "|", ligne[1], "|", ligne[2], "|")
    zone: str = demander_choix("Zone (1 à 6) : ", ["1", "2", "3", "4", "5", "6"])
    choix: tuple = position_zone(cage, zone)
    hasard: tuple = (random.randint(0, 1), random.randint(0, 2))    # le gardien ou le tireur adverse
    if gameState["poste"] == "gardien":
        if choix == hasard or (choix[1] == hasard[1] and gameState["stat_poste"] >= 80):
            print("ARRÊT !")
            res = True
        else:
            print("Le tireur vous prend à contre-pied. But.")
    elif choix[0] == 0 and not chance(gameState["stat_poste"]):
        print("Trop haut ! Le ballon passe au-dessus de la barre.")   # viser en haut est risqué
    elif choix == hasard:
        print("Le gardien a plongé du bon côté : arrêt !")
    else:
        print("BUT !")
        res = True
    return res


def tirs_au_but(gameState: dict, niveau_adversaire: int) -> bool:
    res: bool = False
    cage: list = [["1", "2", "3"], ["4", "5", "6"]]
    score: list = [0, 0]                       # [nous, eux]
    reussite_adverse: int = 75 + (niveau_adversaire - gameState["note_générale"]) // 2
    tour: int = 1
    while tour <= 5 or score[0] == score[1]:
        print("--- Tour", tour, "---")
        joueur_actif: bool = tour == 1 or tour >= 5
        if joueur_actif and gameState["poste"] != "gardien":
            if action_penalty(gameState, cage):
                score[0] = score[0] + 1
        elif chance(75):
            score[0] = score[0] + 1
            print("Votre coéquipier marque.")
        else:
            print("Votre coéquipier rate !")
        if joueur_actif and gameState["poste"] == "gardien":
            if not action_penalty(gameState, cage):
                score[1] = score[1] + 1
        elif chance(reussite_adverse):
            score[1] = score[1] + 1
            print("L'adversaire marque.")
        else:
            print("L'adversaire rate !")
        print("Score de la séance :", score[0], "-", score[1])
        tour = tour + 1
    if score[0] > score[1]:
        res = True
    return res