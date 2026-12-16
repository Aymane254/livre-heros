from OUTILS.combat import modifier_note
from OUTILS.football import changer_club, demander_choix
#  prêté à Nancy, le joueur choisit entre faire la fête et se préparer pour l'entraînement.


def page4(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    changer_club(gameState, "Nancy", "Ligue 2")
    print("Vous rejoignez le club de Nancy pour cette saison\n")
    print("Vous avez entraînement demain matin, mais votre bande de potes veut fêter votre arrivée\n")
    print(" 1 - on n'a qu'une vie, autant faire la fête  2 - se préparer mentalement pour l'entraînement ")
    preparation: str = demander_choix("Votre choix ? ", ["1", "2"])

    if preparation == "1":
        note_ok = modifier_note(gameState, -5)
        print("Vous n'arrivez pas à marcher droit de toute la séance, vous faites une très mauvaise impression au coach")
        print("Votre note chute à", gameState["note_générale"])
        res = 7
    elif preparation == "2":
        note_ok = modifier_note(gameState, +4)
        print("Le coach et l'équipe vous font déjà confiance")
        print("Votre note augmente à", gameState["note_générale"])
        res = 7
    if note_ok == False:
        res = -1
    return res
