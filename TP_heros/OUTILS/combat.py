import random
from OUTILS.football import demander_choix

# La fonction permet de changer la note générale (au maximum 100) et renvoie False si elle tombe à 55 ou moins : la page renvoie alors -1 (game over).
def modifier_note(gameState: dict, ajout_note: int) -> bool:
    res: bool = True
    if gameState["note_générale"] + ajout_note > gameState["note_générale_min"]:
        gameState["note_générale"] = gameState["note_générale"] + ajout_note
        if gameState["note_générale"] > gameState["note_générale_max"]:
            gameState["note_générale"] = gameState["note_générale_max"]    
    else:
        res = False
        gameState["note_générale"] = gameState["note_générale"] + ajout_note
        print("votre note est de", gameState["note_générale"])
        print("Votre niveau est tombé trop bas, plus aucun club ne veut de vous...")
    return res


# La fonction permet de faire un duel en deux manches gagnantes : à chaque manche, l'adversaire devine une action au hasard
def duel(gameState: dict, adversaire: dict) -> bool:
    res: bool = False
    manches_joueur: int = 0
    manches_adversaire: int = 0
    niveau_joueur: int = (gameState["note_générale"] + gameState["stat_poste"]) // 2
    print("DUEL contre", adversaire["nom"], "(niveau", str(adversaire["niveau"]) + ")")
    while manches_joueur < 2 and manches_adversaire < 2:
        for i in range(len(adversaire["actions"])):
            print(i + 1, "-", adversaire["actions"][i])
        action: str = demander_choix("> ", ["1", "2", "3"])
        lecture: str = str(random.randint(1, 3))   # ce que l'adversaire a anticipé
        if action == lecture:
            print(adversaire["nom"], "a lu votre action !")
            manches_adversaire = manches_adversaire + 1
        elif random.randint(1, 100) <= 70 + niveau_joueur - adversaire["niveau"]:
            print("Ça passe !")
            manches_joueur = manches_joueur + 1
        else:
            print("Raté de peu...")
            manches_adversaire = manches_adversaire + 1
        print("Manches :", manches_joueur, "-", manches_adversaire)
    if manches_joueur == 2:
        res = True
    return res

# La fonction permet de  préparer l'adversaire selon le poste (un attaquant face à un gardien, sinon un défenseur), puis lance le duel.
def duel_poste(gameState: dict, niveau: int) -> bool:
    res: bool = False
    adversaire: dict = {
        "nom": "l'adversaire",
        "niveau": niveau,
        "actions": ["Crochet", "Accélération", "Frappe rapide"],
    }
    if gameState["poste"] == "gardien":
        adversaire["nom"] = "l'attaquant"
        adversaire["actions"] = ["Rester debout", "Plonger dans ses pieds", "Fermer l'angle"]
    res = duel(gameState, adversaire)
    return res
