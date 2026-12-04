from OUTILS.football import changer_club


def page1(gameState: dict) -> int:
    res: int = -2

    print("=== BIENVENUE DANS VOTRE CARRIÈRE DE FOOTBALLEUR ! ===")
    print("Vous avez 18 ans et vous rêvez de devenir une légende.")
    print("À chaque page, tapez le numéro de votre choix : vos décisions changent la suite.")
    print("Votre note générale va de 55 à 100. Si elle tombe à 55, votre carrière s'arrete.")
    print("Votre poste et votre origine changent l'histoire : buts ou arrêts, sélection, fin de carrière.")
    print("votre objectif est d'avoir la meilleure note à la fin de votre carrière\n")
    

    print(gameState['nom'], ", plusieurs clubs sont intéressés par votre talent.\n")
    print("Choisissez le club qui vous permettra d'entrer dans le monde professionnel.\n")
    print("1 - Lyon (Ligue 1)   2 - Guingamp (Ligue 2) ")
    choix: str = input("> ")

    if choix == "1":
        changer_club(gameState, "Lyon", "Ligue 1")
        res = 2
    elif choix == "2":
        changer_club(gameState, "Guingamp", "Ligue 2")
        res = 3
    else:
        print("Choix invalide.")
        res = 1

    return res