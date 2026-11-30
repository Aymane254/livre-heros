from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix


def page5(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    print("Vous refusez le prêt et restez à Lyon, sur le banc.")
    print()
    print("Les semaines passent et vous voyez les matchs d'en dehors du terrain.")
    print()
    print("1 - Vous restez après les séances pour vous entraîner seul.")
    print("2 - Vous boudez et allez voir l'entraîneur pour vous plaindre.")
    choix: str = demander_choix("> ", ["1", "2"])
    if choix == "1":
        note_ok = modifier_note(gameState, +3)
        print("Le staff remarque votre état d'esprit. Votre note passe à", gameState["note_générale"])
        res = 6
    elif choix == "2":
        note_ok = modifier_note(gameState, -5)
        print("L'entraîneur vous écarte du groupe. Votre note chute à", gameState["note_générale"])
        if gameState["note_générale"] < gameState["note_générale_min"] + 3:
            print("Le club résilie votre contrat. Votre carrière s'arrête ici !")
            res = -1
        else:
            res = 6
    if note_ok == False:
        res = -1
    return res
