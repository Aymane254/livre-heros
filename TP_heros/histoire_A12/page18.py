from OUTILS.football import choisir_club

# deuxième mercato : de grands clubs européens font des offres selon la note.
def page18(gameState: dict) -> int:
    res: int = -2
    catalogue: list = [
        {"nom": "Marseille", "ligue": "Ligue 1", "note_min": 69},
        {"nom": "Monaco", "ligue": "Ligue 1", "note_min": 71},
        {"nom": "FC Porto", "ligue": "Portugal", "note_min": 72, "pays": "Portugal"},
        {"nom": "Aston Villa", "ligue": "Angleterre", "note_min": 73},
        {"nom": "Dortmund", "ligue": "Allemagne", "note_min": 75},
        {"nom": "Atlético Madrid", "ligue": "Espagne", "note_min": 77},
        {"nom": "Paris Saint-Germain", "ligue": "Ligue 1", "note_min": 79},
    ]

    print("=== MERCATO : SAISON", gameState["saison"], "===")
    print("Âge :", gameState["age"], "ans - Note :", gameState["note_générale"], "- Agent :", gameState["agent"])
    gameState["offre"] = choisir_club(gameState, catalogue)

    if len(gameState["offre"]) == 0:
        print("Vous restez à", gameState["club"] + ".")
        res = 21
    else:
        print("Place à la négociation avec", gameState["offre"]["nom"] + ".")
        res = 19

    return res
