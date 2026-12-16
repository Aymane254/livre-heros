from ASCII.ascii_stade import ascii_stade
from ASCII.ascii_trophee import ascii_trophee
from OUTILS.football import demander_choix, jouer_match, infos_origine, ajouter_trophee

# le sélectionneur l'appelle (condition avec and / or / not), le joueur dispute la compétition de son continent.


def page29(gameState: dict) -> int:
    res: int = -2
    score: tuple = (0, 0)
    selections: list = infos_origine(gameState["origine"])["selections"]
    seuil: int = 76                    
    coupe: str = "Euro"
    finalistes: dict = {"Euro": "l'Allemagne", "Coupe d'Afrique des nations": "le Nigeria",
                   
                    "Copa América": "l'Argentine", "Coupe d'Asie": "la Corée du Sud"}
    choix_possibles: list = []

    print("=== L'ÉTÉ DES SÉLECTIONS ===")
    
    if gameState["selection"] == "" and gameState["note_générale"] >= 70:
        print("Le téléphone sonne : on vous propose de jouer pour votre pays.")
        for i in range(len(selections)):
            print(i + 1, "-", selections[i])
            choix_possibles.append(str(i + 1))
        choix: str = demander_choix("> ", choix_possibles)
        gameState["selection"] = selections[int(choix) - 1]

    
    if gameState["selection"] != "France":
        seuil = 70
        coupe = infos_origine(gameState["origine"])["coupe"]
    selectionne: bool = gameState["selection"] != "" and (gameState["note_générale"] >= seuil or (gameState["capitaine"] and not gameState["blessures"] > 1))

    if not selectionne:
        print("La liste pour la", coupe, "tombe à la télévision... votre nom n'y est pas.")
        res = 31
    else:
        ascii_stade()
        print("Vous êtes dans la liste de", gameState["selection"], "pour la", coupe + " ! Finale contre", finalistes[coupe] + ".")
        score = jouer_match(gameState, gameState["selection"], finalistes[coupe], 76, 0)
        if score[0] > score[1]:
            ascii_trophee()
            ajouter_trophee(gameState, coupe + " avec " + gameState["selection"])
            print("Deux ans plus tard, vous voilà en finale de la Coupe du monde...")
            res = 30
        else:
            print("Défaite en finale de la", coupe + ".")
            res = 31

    return res
