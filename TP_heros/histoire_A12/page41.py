from OUTILS.football import demander_choix, gagner_argent, modifier_reputation


def page41(gameState: dict) -> int:
    res: int = -2
    choix_possibles: list = ["1", "2", "4"]

    print("=== L'APRÈS-CARRIÈRE ===")
    print("Que faites-vous maintenant ?")
    print("1 - Entraîneur : vous passez vos diplômes")
    print("2 - Consultant à la télévision")
    # devenir président demande beaucoup d'argent
    if gameState["argent"] >= 10000000:
        print("3 - Président de club : vous rachetez", gameState["historique_clubs"][0])
        choix_possibles.append("3")
    print("4 - Homme d'affaires : vous lancez votre marque")
    # seul un ancien international peut devenir sélectionneur
    if gameState["selection"] != "":
        print("5 - Sélectionneur de l'équipe nationale :", gameState["selection"])
        choix_possibles.append("5")
    choix: str = demander_choix("> ", choix_possibles)

    if choix == "1":
        gameState["reconversion"] = "entraîneur"
        print("Cinq ans plus tard, vous entraînez l'équipe où tout a commencé.")
    elif choix == "2":
        gameState["reconversion"] = "consultant"
        gagner_argent(gameState, 500000)
        print("Vos analyses font le buzz chaque dimanche soir.")
    elif choix == "3":
        gameState["reconversion"] = "président"
        gagner_argent(gameState, -10000000)
        modifier_reputation(gameState, +10)
        print("Le club vous appartient. Les supporters sont aux anges.")
    elif choix == "4":
        gameState["reconversion"] = "homme d'affaires"
        gagner_argent(gameState, 1000000)
        print("Votre marque de vêtements se vend dans toute l'Europe.")
    elif choix == "5":
        gameState["reconversion"] = "sélectionneur"
        print("Quelques années plus tard, la fédération de", gameState["selection"], "vous confie l'équipe.")
    res = 42

    return res
