from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, modifier_reputation

#  conflit avec la star du vestiaire ; en lui tenant tête, le joueur peut récupérer son numéro ou se le mettre à dos.
def page21(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    numero_star: int = 10             

    print("=== SAISON", gameState["saison"], "à", gameState["club"], "===")
    print("Dans le vestiaire, Marco Vellini, la star de l'équipe, vous prend de haut :")
    if gameState["poste"] == "gardien":
        print("« Quand tu fait tes relances, c'est à moi que tu donnes le ballon. Toujours. »")
    else:
        print("« Ici, les coups francs, c'est moi qui les tire. Toi, juste tu cours. »")
    print("1 - Vous lui tenez tête devant tout le monde")
    print("2 - Vous baissez les yeux")
    print("3 - Vous en parlez calmement au coach")
    choix: str = demander_choix("> ", ["1", "2", "3"])

    if choix == "1":
        modifier_reputation(gameState, +5)
        if gameState["note_générale"] >= 75:
            print("Le coach vous donne raison. Mieux : il vous donne le numéro de Vellini !")
            temporaire: int = gameState["numero"]
            gameState["numero"] = numero_star
            numero_star = temporaire
            print("Vous portez maintenant le", gameState["numero"], "et Vellini le", numero_star)
            note_ok = modifier_note(gameState, +2)
        else:
            print("Le coach prend le parti de Vellini. Vous êtes mis sur le banc.")
            note_ok = modifier_note(gameState, -3)
        res = 22
    elif choix == "2":
        print("Vellini garde le pouvoir et vous restez dans son ombre.")
        note_ok = modifier_note(gameState, -1)
        res = 22
    elif choix == "3":
        print("Le coach organise une discussion. L'ambiance s'apaise.")
        note_ok = modifier_note(gameState, +1)
        res = 22

    if note_ok == False:
        res = -1
    return res