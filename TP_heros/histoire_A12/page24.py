from ASCII.ascii_trophee import ascii_trophee
from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, ajouter_trophee, modifier_reputation

# le joueur gagne le trophée et choisit comment le célébrer.

def page24(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    ascii_trophee()
    print("VOUS AVEZ GAGNÉ LA", gameState["competition"].upper(), "!")
    ajouter_trophee(gameState, gameState["competition"] + " avec " + gameState["club"])
    note_ok = modifier_note(gameState, +3)
    print("Comment célébrez-vous ?")
    print("1 - Avec les supporters, sur le bus à impériale")
    print("2 - Avec votre famille, loin des caméras")
    print("3 - Dans la boîte de nuit la plus chère de la ville")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        modifier_reputation(gameState, +10)
        print("Les supporters chantent votre nom toute la nuit.")
        res = 25
    elif choix == "2":
        modifier_reputation(gameState, +3)
        print("Votre mère pleure en voyant la médaille.")
        res = 25
    elif choix == "3":
        modifier_reputation(gameState, -3)
        print("Les photos de la soirée sortent le lendemain...")
        res = 25

    if note_ok == False:
        res = -1
    return res
