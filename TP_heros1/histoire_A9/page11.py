from OUTILS.football import demander_choix, modifier_reputation

# le joueur choisit son agent, qui change son salaire et les clubs qui s'intéressent à lui.
def page11(gameState: dict) -> int:
    res: int = -2

    print("Deux agents veulent gérer votre carrière.")
    print("1 - Karim Benali : sérieux et discret, il prend 5 % de commission")
    print("2 - Jorge Mendoza : l'agent des stars, il prend 15 % mais vous ouvre toutes les portes")
    print("3 - Vous gérez seul votre carrière")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        gameState["agent"] = "sérieux"
        print("Karim vous conseille de rester concentré sur le terrain.")
        res = 12
    elif choix == "2":
        gameState["agent"] = "star"
        modifier_reputation(gameState, +10)
        print("Dès le lendemain, votre nom apparaît dans les rumeurs de transfert.")
        res = 12
    elif choix == "3":
        gameState["agent"] = "aucun"
        print("Vous ne payez pas de commission, mais personne ne négociera à votre place.")
        res = 12

    return res
