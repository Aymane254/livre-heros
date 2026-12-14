from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, enregistrer_saison, afficher_carriere, afficher_fiche, gagner_argent, modifier_reputation, changer_club

# fin de la saison 1 : bilan, salaire, retour de prêt, puis choix des vacances
def page8(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    print("=== FIN DE LA SAISON", gameState["saison"], "===")

    enregistrer_saison(gameState)
    afficher_carriere(gameState)
    afficher_fiche(gameState)

    if gameState["club"] == "Nancy":
        print("Votre prêt à Nancy est terminé : retour à Lyon.")
        changer_club(gameState, "Lyon", "Ligue 1")

    print("C'est l'été ! Comment allez vous organiser vos vacances ?")
    print("1 - Repos total au soleil")
    print("2 - Stage de préparation privé (coûte 20000 euros)")
    print("3 - Tournée de soirées et de pubs sponsorisées")
    if gameState["origine"] == "France":
        print("4 - Rester dans votre quartier et jouer au city-stade avec les petits")
    else:
        print("4 - Partir au pays, en famille (" + gameState["origine"] + ")")
    choix: str = demander_choix("> ", ["1", "2", "3", "4"])

    if choix == "1":
        print("Vous revenez seulement reposé, rien de plus.")
        res = 9
    elif choix == "2":
        if gameState["argent"] >= 20000:
            gagner_argent(gameState, -20000)
            note_ok = modifier_note(gameState, +3)
            print("Vous revenez affûté comme jamais. Note :", gameState["note_générale"])
        else:
            print("Vous n'avez pas assez d'argent, vous vous entraînez seul au parc.")
            note_ok = modifier_note(gameState, +1)
        res = 9
    elif choix == "3":
        gagner_argent(gameState, 30000)
        modifier_reputation(gameState, +5)
        note_ok = modifier_note(gameState, -2)
        print("Votre nom circule, mais vous revenez avec 3 kilos en trop.")
        res = 9
    elif choix == "4":
        modifier_reputation(gameState, +4)
        if gameState["origine"] == "France":
            print("Les petits du quartier filment vos gestes : la vidéo fait un million de vues.")
        else:
            print("Dans votre pays, tout le monde vous reconnaît. La fédération de", gameState["origine"], "vous a repéré...")
        res = 9

    if note_ok == False:
        res = -1
    return res

