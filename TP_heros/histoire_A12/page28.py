from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, changer_club


# Dans un grand club, le joueur doit soit gagner sa place face à un international, soit partir en prêt ou changer de poste.


def page28(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    postes_champ: list = ["défenseur", "milieu", "attaquant"]
    stats_postes: dict = {"défenseur": "tacle", "milieu": "vision du jeu", "attaquant": "finition"}

    print("Présentation officielle à", gameState["club"], "devant 60 000 personnes.")
    print("Mais à votre poste joue Lucas Ferreira, international et chouchou du coach.")
    print("1 - Vous vous battez à l'entraînement pour lui prendre sa place")
    print("2 - Vous demandez un prêt à Séville en janvier pour jouer")
    if gameState["poste"] == "gardien":
        print("3 - Vous travaillez votre jeu au pied pour séduire le coach")
    else:
        print("3 - Vous proposez au coach de changer de poste")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        if gameState["note_générale"] >= 82:
            print("Après trois mois, Ferreira est sur le banc. La place est à vous !")
            note_ok = modifier_note(gameState, +3)
        else:
            print("Vous progressez au contact des meilleurs, mais restez remplaçant.")
            note_ok = modifier_note(gameState, +1)
        res = 29
    elif choix == "2":
        changer_club(gameState, "Séville", "Espagne")
        note_ok = modifier_note(gameState, +2)
        res = 29
    elif choix == "3" and gameState["poste"] == "gardien":
        print("Vos relances deviennent des passes décisives. Le coach vous titularise.")
        note_ok = modifier_note(gameState, +2)
        res = 29
    elif choix == "3":
        print("Quel nouveau poste ?")
        for i in range(len(postes_champ)):
            print(i + 1, "-", postes_champ[i])
        nouveau: str = postes_champ[int(demander_choix("> ", ["1", "2", "3"])) - 1]
        if nouveau == gameState["poste"]:
            print("C'est déjà votre poste ! Le coach rigole et vous laisse sur le banc.")
        else:
            gameState["poste"] = nouveau
            gameState["stat_poste_nom"] = stats_postes[nouveau]
            gameState["stat_poste"] = gameState["stat_poste"] - 10     # il faut tout réapprendre
            print("Vous voilà", nouveau, "(" + gameState["stat_poste_nom"], ":", str(gameState["stat_poste"]) + "). Le coach adore votre polyvalence.")
            note_ok = modifier_note(gameState, +1)
        res = 29

    if note_ok == False:
        res = -1
    return res
