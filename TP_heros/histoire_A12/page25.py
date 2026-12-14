from ASCII.ascii_ballon_or import ascii_ballon_or
from OUTILS.football import enregistrer_saison, afficher_carriere, ajouter_trophee

# fin de la saison 3 : bilan, et prix du meilleur jeune joueur du monde si la note et l'âge le permettent.


def page25(gameState: dict) -> int:
    res: int = -2

    print("=== FIN DE LA SAISON", gameState["saison"], "===")
    enregistrer_saison(gameState)
    afficher_carriere(gameState)
    
    if gameState["note_générale"] >= 80 and gameState["age"] <= 23:
        ascii_ballon_or()
        print("Cérémonie à Paris : vous êtes élu meilleur jeune joueur du monde !")
        ajouter_trophee(gameState, "Meilleur jeune joueur du monde")
        res = 26
    else:
        print("L'été arrive, et avec lui de nouvelles propositions...")
        res = 26

    return res
