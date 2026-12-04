from OUTILS.combat import modifier_note
from OUTILS.football import modifier_reputation


def page20(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    bonjour: dict = {"Portugal": "ola", "Allemagne": "hallo", "Espagne": "hola", "Angleterre": "hello"}
    attendu: str = bonjour[gameState["ligue"]]
    essais: int = 3
    trouve: bool = False

    print("Premier jour à", gameState["club"] + ". Pour le bizutage, vous devez saluer le vestiaire dans la langue du pays.")
    print("Indice : le mot commence par", attendu[0], "et contient", len(attendu), "lettres.")
    while essais > 0 and not trouve:
        mot: str = input("Votre mot : ").lower().strip()
        if mot == attendu:
            trouve = True
        else:
            essais = essais - 1
            print("Les joueurs se moquent de vous. Il reste", essais, "essai(s).")

    if trouve:
        print("« " + attendu.upper() + " ! » Le vestiaire vous applaudit, vous êtes adopté.")
        modifier_reputation(gameState, +5)
        note_ok = modifier_note(gameState, +1)
    else:
        print("Vous devez chanter devant tout le monde au dîner d'équipe... Bon courage.")
        modifier_reputation(gameState, -2)
    res = 21

    if note_ok == False:
        res = -1
    return res
