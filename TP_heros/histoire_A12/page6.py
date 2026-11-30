from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, ajouter_action


def page6(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    print("Match de coupe : le coach vous lance dans le grand bain en deuxième mi-temps")
    print()
    gameState["matchs_saison"] = gameState["matchs_saison"] + 1
    if gameState["poste"] == "gardien":
        print("Votre équipe mène 1 à 0 à 10 minutes de la fin, et l'adversaire attaque sans arrêt.")
        print("Un centre arrive dans votre surface, deux attaquants sont au point de penalty.")
        print("1 - vous sortez boxer le ballon  2 - vous restez sur votre ligne  3 - vous criez à vos défenseurs de dégager")
        occasion: str = demander_choix("Que faites-vous ? ", ["1", "2", "3"])
        if occasion == "1":
            note_ok = modifier_note(gameState, +5)
            ajouter_action(gameState, 1)
            print("Sortie autoritaire, le ballon est dégagé. Votre note passe à", gameState["note_générale"])
            res = 8
        elif occasion == "2":
            note_ok = modifier_note(gameState, -3)
            print("La tête adverse vous surprend : égalisation. Votre note passe à", gameState["note_générale"])
            res = 8
        elif occasion == "3":
            note_ok = modifier_note(gameState, +2)
            print("Votre défenseur dégage en touche. Le coach apprécie votre voix. Note :", gameState["note_générale"])
            res = 8
    else:
        print("Votre équipe est menée 1 à 0 à 10 minutes de la fin du match")
        print()
        print("Vous avez une occasion de but pour vous permettre d'égaliser")
        print()
        print("1 - vous servez un coéquipier mieux placé  2 - vous tentez la frappe de loin  3 - vous tentez de dribbler tous les défenseurs restants")
        occasion: str = demander_choix("Que faites-vous ? ", ["1", "2", "3"])
        if occasion == "1":
            note_ok = modifier_note(gameState, +4)
            print("Passe parfaite, vous avez la passe décisive du but égalisateur")
            print("Vous passez à", gameState["note_générale"], "de note")
            res = 8
        elif occasion == "2":
            note_ok = modifier_note(gameState, -3)
            print("La frappe finit dans les tribunes. Votre note passe à", gameState["note_générale"])
            res = 8
        elif occasion == "3":
            note_ok = modifier_note(gameState, +6)
            ajouter_action(gameState, 1)
            print("Vous marquez le but de l'année et choquez tout le monde. Votre note passe à", gameState["note_générale"])
            res = 8
    if note_ok == False:
        res = -1
    return res
