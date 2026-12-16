from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, chance

# une douleur à la cuisse oblige le joueur à choisir entre jouer quand même ou se reposer.
def page14(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    risque: int = 30                  

    print("Veille de match. Vous sentez une douleur à l'arrière de la cuisse.")
    if gameState["fatigue"]:
        print("Le préparateur physique vous met en garde.")
        risque = 65
    print("1 - Vous jouez quand même, l'équipe a besoin de vous")
    print("2 - Vous prévenez le médecin et restez au repos")
    choix: str = demander_choix("> ", ["1", "2"])

    if choix == "1":
        if chance(risque):
            print("20e minute : votre cuisse lâche. Vous sortez sur civière.")
            res = 15
        else:
            print("La douleur passe, vous faites un grand match !")
            note_ok = modifier_note(gameState, +2)
            res = 16
    elif choix == "2":
        print("bon choix. Vous ratez un match mais revenez à 100 %.")
        gameState["fatigue"] = False
        note_ok = modifier_note(gameState, -1)
        res = 16

    if note_ok == False:
        res = -1
    return res
