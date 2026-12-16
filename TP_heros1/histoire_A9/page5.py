from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix

# resté sur le banc à Lyon, le joueur choisit entre s'entraîner seul et aller se plaindre au coach.

def page5(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    print("Vous refusez le prêt et restez à Lyon, sur le banc.\n")
    print("Les semaines passent et vous voyez les matchs d'en dehors du terrain.\n")
    print("1 - Vous restez après les séances pour vous entraîner seul.")
    print("2 - Vous allez voir l'entraîneur pour lui en parler.")
    choix: str = demander_choix("> ", ["1", "2"])
    if choix == "1":
        note_ok = modifier_note(gameState, +3)
        print("Le staff remarque votre état d'esprit. Votre note passe à", gameState["note_générale"])
        res = 6
    elif choix == "2":
        note_ok = modifier_note(gameState, -9)
        print("les tons montent, L'entraîneur vous écarte du groupe. Votre note chute à", gameState["note_générale"])
        res = -1
    if note_ok == False:
        res = -1
    return res
