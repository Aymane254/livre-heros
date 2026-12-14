from OUTILS.football import choisir_club, changer_club

# mercato d'été : le joueur choisit parmi les clubs intéressés selon sa note, ou il reste dans son club.

def page9(gameState: dict) -> int:
    res: int = -2
   
    catalogue: list = [
        {"nom": "Paris FC", "ligue": "Ligue 2", "note_min": 58},
        {"nom": "Brest", "ligue": "Ligue 1", "note_min": 63},
        {"nom": "Lens", "ligue": "Ligue 1", "note_min": 66},
        {"nom": "Lille", "ligue": "Ligue 1", "note_min": 68},
        {"nom": "Benfica", "ligue": "Portugal", "note_min": 70, "pays": "Portugal"},
    ]
    offre: dict = {}

    print("=== MERCATO D'ÉTÉ ===")
    print("vous surveillez votre téléphone en attente de nouvelles offres. Note actuelle :", gameState["note_générale"])
    offre = choisir_club(gameState, catalogue)

    if len(offre) == 0:
        print("Vous restez à", gameState["club"], "et comptez bien y gagner votre place.")
    else:
        changer_club(gameState, offre["nom"], offre["ligue"])
        print("Les supporters de", offre["nom"], "vous accueillent à l'aéroport !")
    res = 10                          
    return res
