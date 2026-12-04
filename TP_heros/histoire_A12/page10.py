from ASCII.ascii_maillot import ascii_maillot
from OUTILS.combat import modifier_note
from OUTILS.football import saisir_nombre, modifier_reputation


def page10(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    flocage: str = ""

    ascii_maillot()
    print("L'intendant de", gameState["club"], "vous demande quel numéro voulez vous floquer sur votre maillot.")
    gameState["numero"] = saisir_nombre("Numéro (1 à 99) : ", 1, 99)

    
    for lettre in gameState["nom"].upper():
        flocage = flocage + lettre + " "
    print("   ", flocage)
    print("       ", gameState["numero"])


    if gameState["numero"] == 1 and gameState["poste"] == "gardien":
        print("Le numéro 1, le numéro des grands gardiens. Logique.")
        note_ok = modifier_note(gameState, +1)
    elif gameState["numero"] == 1:
        print("Un joueur de champ avec le 1 ? Le gardien titulaire vous regarde de travers...")
        modifier_reputation(gameState, -3)
    elif gameState["numero"] == 10 or gameState["numero"] == 7 or gameState["numero"] == 9:
        print("Un numéro mythique ! Les supporters vous attendent au tournant.")
        modifier_reputation(gameState, +5)
        if gameState["note_générale"] < 68:
            print("La pression vous paralyse lors des premiers matchs.")
            note_ok = modifier_note(gameState, -2)
    elif gameState["numero"] > 50:
        print("Un numéro original. Les journalistes adorent.")
        modifier_reputation(gameState, +2)
    elif gameState["numero"] % 2 == 0:
        print("Un numéro pair, classique et sobre.")
    else:
        print("Un numéro impair, comme votre caractère.")
    res = 11

    if note_ok == False:
        res = -1
    return res
