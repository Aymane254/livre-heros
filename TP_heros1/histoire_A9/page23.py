from OUTILS.combat import modifier_note
from OUTILS.penalty import tirs_au_but

# finale aux tirs au but : 4-3 après quatre tours, le joueur a une seule tentative au 5e tir.

def page23(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    finaliste: str = "Liverpool"
    if gameState["competition"] == "Coupe de France":
        finaliste = "Monaco"
    print("FINALE de", gameState["competition"], "contre", finaliste + ".")
    print("120 minutes de combat, 1-1. Tout va se jouer aux tirs au but...")
    gameState["matchs_saison"] = gameState["matchs_saison"] + 1
    if tirs_au_but(gameState):
        res = 24
    else:
        print(finaliste, "soulève la coupe sous vos yeux.")
        note_ok = modifier_note(gameState, -1)
        res = 25

    if note_ok == False:
        res = -1
    return res