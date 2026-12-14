from OUTILS.football import demander_choix, modifier_reputation, gagner_argent, chance, changer_club

# le scandale n'arrive qu'à un joueur « fêtard » ; sa réaction décide s'il reste dans son club, sinon un magazine salue son sérieux.

def page33(gameState: dict) -> int:
    res: int = -2

    print("Un matin, un magazine publie des photos de vous en soirée la veille d'un match.")
    print("1 - Vous vous excusez publiquement")
    print("2 - Vous niez : « Ce n'est pas moi sur les photos. »")
    print("3 - Vous attaquez le magazine en justice (coûte 100000 euros)")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        modifier_reputation(gameState, -5)
    elif choix == "2":
        if chance(50):
            print("L'affaire est vite oubliée.")
        else:
            print("Une vidéo sort deux jours plus tard. C'est pire que tout.")
            modifier_reputation(gameState, -30)
    elif choix == "3":
        gagner_argent(gameState, -100000)
        modifier_reputation(gameState, -10)
        print("Le procès dure des mois et tout le monde en parle.")

    # avec une très mauvaise réputation, le club se sépare du joueur
    if gameState["reputation"] < 30:
        print(gameState["club"], "annonce la fin de votre contrat.")
        print("Seul Brest vous offre une seconde chance.")
        changer_club(gameState, "Brest", "Ligue 1")
        res = 34
    else:
        print("Le club vous garde sa confiance.")
        res = 34

    return res
