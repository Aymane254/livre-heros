from OUTILS.football import demander_choix, enregistrer_saison, saison_rapide, infos_origine, modifier_reputation

# 3 saisons passent, puis le joueur choisit sa fin de carrière.


def page37(gameState: dict) -> int:
    res: int = -2

    enregistrer_saison(gameState)
    print("=== LES DERNIÈRES ANNÉES ===")
    for annee in range(3):
        saison_rapide(gameState, 30)
    print("Vous avez", gameState["age"], "ans. Votre corps vous le fait sentir chaque matin.")
    print("Votre agent vous demande ce que vous voulez faire pour la fin de votre carrière :")
    print("1 - Revenir dans votre premier club,", gameState["historique_clubs"][0])
    print("2 - Continuer au plus haut niveau, coûte que coûte")
    print("3 - Prendre votre retraite maintenant")
    print("4 - Finir votre carrière à", infos_origine(gameState["origine"])["club_pays"][0], "(le club de vos racines)")
    choix: str = demander_choix("> ", ["1", "2", "3", "4"])

    if choix == "1":
        res = 38
    elif choix == "2":
        res = 39
    elif choix == "3":
        print("Vous annoncez votre retraite à", gameState["age"], "ans, en conférence de presse, les larmes aux yeux.")
        modifier_reputation(gameState, +5)
        res = 41
    elif choix == "4":
        res = 40

    return res
