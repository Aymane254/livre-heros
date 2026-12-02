from OUTILS.football import changer_club


def page1(gameState: dict) -> int:
    res: int = -2

    print(gameState['nom'], ", plusieurs clubs sont intéressés par votre talent.")
    print()
    print("Choisissez le club qui vous permettra d'entrer dans le monde professionnel.")
    print()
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