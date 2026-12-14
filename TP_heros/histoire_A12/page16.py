from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, jouer_match, modifier_reputation, infos_origine

# le joueur choisit sa sélection espoirs parmi celles permises par son origine, ou refuse.
def page16(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    score: tuple = (0, 0)
    selections: list = infos_origine(gameState["origine"])["selections"]
    choix_possibles: list = []

    print("Vos performances sont remarquées : on vous appelle en sélection espoirs !")
    for i in range(len(selections)):
        print(i + 1, "- L'équipe", selections[i], "espoirs")
        choix_possibles.append(str(i + 1))
    print("0 - Vous refusez pour vous concentrer sur votre club ")
    choix_possibles.append("0")
    choix: str = demander_choix("> ", choix_possibles)

    if choix == "0":
        print("Votre club apprécie votre engagement mais vous décevez une partie de des supporters de votre sélection.")
        note_ok = modifier_note(gameState, +1)
        res = 17
    else:
        gameState["selection"] = selections[int(choix) - 1]
        if gameState["selection"] != "France":
            print("Au pays de vos origines, c'est la fête : votre maillot se vend partout !")
            modifier_reputation(gameState, +5)
        print("Premier match avec", gameState["selection"], "espoirs !")
        adversaire: str = "l'Espagne espoirs"
        if gameState["selection"] == "Espagne":
            adversaire = "l'Italie espoirs"
        score = jouer_match(gameState, gameState["selection"] + " espoirs", adversaire, 70, 0)
        if score[0] >= score[1]:
            print("Bon résultat, le sélectionneur des A vous a vu.")
            note_ok = modifier_note(gameState, +2)
        else:
            print("Défaite, mais vous avez découvert le niveau international.")
        res = 17

    if note_ok == False:
        res = -1
    return res
