import random
from OUTILS.football import demander_choix, chance

# La fonction perme de parcourir la cage (liste de listes) avec deux boucles et renvoie la position (ligne, colonne) de la zone choisie.
def position_zone(cage: list, zone: str) -> tuple:
    
    res: tuple = (0, 0)
    for l in range(len(cage)):
        for c in range(len(cage[0])):
            if cage[l][c] == zone:
                res = (l, c)
    return res

#  le joueur choisit une zone de la cage : il y tire (joueur de champ) ou il y plonge (gardien) ; renvoie True si l'action est réussit
def action_penalty(gameState: dict, cage: list) -> bool:
    res: bool = False
    for ligne in cage:
        print("|", ligne[0], "|", ligne[1], "|", ligne[2], "|")
    zone: str = demander_choix("Zone (1 à 6) : ", ["1", "2", "3", "4", "5", "6"])
    choix: tuple = position_zone(cage, zone)
    hasard: tuple = (random.randint(0, 1), random.randint(0, 2))    
    if gameState["poste"] == "gardien":
        if choix == hasard or (choix[1] == hasard[1] and gameState["stat_poste"] >= 80):
            print("ARRÊT !")
            res = True
        else:
            print("Le tireur vous prend à contre-pied. But.")
    elif choix[0] == 0 and not chance(gameState["stat_poste"]):
        print("Trop haut ! Le ballon passe au-dessus de la barre.") 
    elif choix == hasard:
        print("Le gardien a plongé du bon côté : arrêt !")
    else:
        print("BUT !")
        res = True
    return res

#  joue 4 tours automatiques des tirs au but qui finissent à un score de 4-3, puis le joueur a une seule tentative au 5e tir : réussie = victoire, ratée = défaite.
def tirs_au_but(gameState: dict) -> bool:
    
    res: bool = False
    cage: list = [["1", "2", "3"], ["4", "5", "6"]]
    score: list = [0, 0]                      
    tour_rate: int = random.randint(1, 4)     

    
    for tour in range(1, 5):
        print("--- Tour", tour, "---")
        score[0] = score[0] + 1
        print("Votre coéquipier marque.")
        if tour == tour_rate:
            print("L'adversaire rate !")
        else:
            score[1] = score[1] + 1
            print("L'adversaire marque.")
        print("Score de la séance :", score[0], "-", score[1])

    
    print("--- Tour 5 --- 4-3 pour votre équipe. Le stade retient son souffle...")
    if gameState["poste"] != "gardien":
        print("C'est vous qui tirez le dernier penalty. Si vous marquez, c'est gagné !")
    else:
        print("Votre coéquipier rate le 5e tir ! Si vous arrêtez le dernier penalty adverse, c'est gagné !")
    if action_penalty(gameState, cage):
        res = True
        print("C'EST GAGNÉ ! Toute l'équipe court vers vous !")
    else:
        print("C'est raté... L'adversaire égalise puis gagne la séance. Vous tombez à genoux.")
    return res