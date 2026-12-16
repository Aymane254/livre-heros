from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, saisir_nombre

# présaison : le joueur se place sur le tableau tactique, puis choisit comment s'entrainer.
def page12(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    
    terrain: list = [
        [".", ".", "."],
        [".", ".", "."],
        [".", ".", ".", "."],
        [" ", ".", " "],
    ]
    noms_lignes: list = ["attaque", "milieu", "défense", "but"]
    ligne_ideale: dict = {"attaquant": 0, "milieu": 1, "défenseur": 2, "gardien": 3}

    print("=== SAISON", gameState["saison"], "- PRÉSAISON à", gameState["club"], "===")
   
    if gameState["note_générale"] >= 80:
        print("Statut : star de l'équipe")
    elif gameState["note_générale"] >= 70:
        print("Statut : titulaire")
    else:
        print("Statut : remplaçant, vous devez faire vos preuves")
    print("Au tableau tactique, le coach vous demande où vous vous voyez :")
    for l in range(len(terrain)):
        places: str = ""
        for c in range(len(terrain[l])):
            places = places + terrain[l][c] + " "
        print(l + 1, noms_lignes[l], ":", places)
    ligne: int = saisir_nombre("Ligne (1 à 4) : ", 1, 4)
    nb_places: int = len(terrain[ligne - 1])          
    colonne: int = saisir_nombre("Place (1 à " + str(nb_places) + ", de gauche à droite) : ", 1, nb_places)
    position: tuple = (ligne - 1, colonne - 1)
    terrain[position[0]][position[1]] = "X"

    for l in range(len(terrain)):
        dessin: str = "|"
        for c in range(len(terrain[l])):
            dessin = dessin + " " + terrain[l][c] + " "
        print(dessin + "|")  
    
    if position[0] == ligne_ideale[gameState["poste"]]:
        print("« Parfait, c'est exactement là que je te veux. »")
        note_ok = modifier_note(gameState, +1)
    elif gameState["poste"] == "gardien" or position[0] == 3:
        print("Le coach éclate de rire : « Tu veux me faire une blague ? »")
        note_ok = modifier_note(gameState, -1)
    else:
        print("« Intéressant... on essaiera peut-être en match amical. »")

    print("Sur quoi travaillez-vous pendant la présaison ?")
    print("1 - Le travail tactique avec le staff")
    print("2 - La musculation, à fond, deux séances par jour")
    print("3 - Le travail spécifique de votre poste (" + gameState["stat_poste_nom"] + ")")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        note_ok = modifier_note(gameState, +2) and note_ok
        print("Vous comprenez enfin ce que le coach attend de vous.")
        res = 13
    elif choix == "2":
        note_ok = modifier_note(gameState, +3) and note_ok
        gameState["fatigue"] = True        
        print("Vous êtes plus puissant... mais vos muscles tirent un peu.")
        res = 13
    elif choix == "3":
        gameState["stat_poste"] = gameState["stat_poste"] + 5
        if gameState["stat_poste"] > 100:
            gameState["stat_poste"] = 100
        print("Votre", gameState["stat_poste_nom"], "passe à", gameState["stat_poste"], "/ 100.")
        res = 13

    if note_ok == False:
        res = -1
    return res
