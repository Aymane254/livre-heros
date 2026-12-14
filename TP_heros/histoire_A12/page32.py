from OUTILS.football import demander_choix, saison_rapide, gagner_argent, modifier_reputation, chance, infos_origine

#  4 saisons passent d'un coup, puis le joueur choisit comment investir son argent


def page32(gameState: dict) -> int:
    res: int = -2

    print("=== LES ANNÉES PASSENT ===")
    # on joue 4 saisons d'un coup, 34 matchs chacune
    for annee in range(4):
        saison_rapide(gameState, 34)
    print("Vous avez maintenant", gameState["age"], "ans et", gameState["argent"], "euros sur votre compte.")

    # chaque mois, vous envoyez 5 % de votre salaire à votre famille, dans la monnaie du pays
    devise: tuple = infos_origine(gameState["origine"])["devise"]
    envoi: int = gameState["salaire"] // 12 * 5 // 100
    montant_local: float = round(envoi * devise[1], 2)
    print("Chaque mois, vous envoyez", envoi, "euros à votre famille, soit", montant_local, devise[0] + ".")
    print("Votre conseiller financier vous propose un investissement :")
    print("1 - Des appartements à Lille (sûr)")
    print("2 - Une start-up de chaussures connectées (risqué)")
    print("3 - Une collection de voitures de sport")
    if gameState["origine"] == "France":
        print("4 - Une fondation pour le foot dans les quartiers")
    else:
        print("4 - Une académie de football au", gameState["origine"])
    choix: str = demander_choix("> ", ["1", "2", "3", "4"])
    mise: int = gameState["argent"] // 4          # on investit un quart de sa fortune

    if choix == "1":
        print("Placement tranquille : +10 %.")
        gagner_argent(gameState, mise // 10)
        res = 33
    elif choix == "2":
        if chance(40):
            print("La start-up est rachetée par une grande marque : jackpot !")
            gagner_argent(gameState, mise * 2)
        else:
            print("La start-up fait faillite.")
            gagner_argent(gameState, -mise)
        res = 33
    elif choix == "3":
        print("Ça brille, mais ça ne rapporte rien.")
        gagner_argent(gameState, -mise)
        modifier_reputation(gameState, -5)
        res = 33
    elif choix == "4":
        print("Des centaines d'enfants jouent grâce à vous.")
        gagner_argent(gameState, -mise // 2)
        modifier_reputation(gameState, +15)
        res = 33

    return res
