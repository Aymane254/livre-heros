from ASCII.ascii_blessure import ascii_blessure
from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, gagner_argent, chance

# blessé gravement, le joueur choisit comment gérer sa rééducation.
def page15(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    ascii_blessure()
    gameState["blessures"] = gameState["blessures"] + 1
    gameState["fatigue"] = False
    print("Diagnostic : déchirure musculaire. Trois mois d'arrêt.")
    note_ok = modifier_note(gameState, -3)
    print("Comment gérez-vous votre rééducation ?")
    print("1 - Retour express : vous voulez rejouer dans un mois")
    print("2 - Patience : vous suivez le protocole du club")
    print("3 - Un kiné privé réputé (coûte 50000 euros)")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        if chance(50):
            print("Rechute ! votre saison est finie.")
            note_ok = modifier_note(gameState, -4)
        else:
            print("Votre pari est gagnant, vous revenez plus vite que prévu.")
            note_ok = modifier_note(gameState, +1)
        res = 17
    elif choix == "2":
        print("Vous revenez lentement mais sûrement.")
        res = 17
    elif choix == "3":
        if gameState["argent"] >= 50000:
            gagner_argent(gameState, -50000)
            print("Le kiné fait des miracles : vous revenez plus fort.")
            note_ok = modifier_note(gameState, +2)
        else:
            print("Vous n'avez pas les moyens. Vous suivez le protocole du club.")
        res = 17

    if note_ok == False:
        res = -1
    return res
