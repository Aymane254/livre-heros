from OUTILS.football import enregistrer_saison, afficher_carriere


def page31(gameState: dict) -> int:
    res: int = -2

    print("=== FIN DE LA SAISON", gameState["saison"], "===")
    enregistrer_saison(gameState)
    afficher_carriere(gameState)
    print("Trophées :", len(gameState["trophees"]), "- Réputation :", gameState["reputation"], "- Argent :", gameState["argent"], "euros")
    res = 32

    return res
