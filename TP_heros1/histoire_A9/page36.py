from ASCII.ascii_trophee import ascii_trophee
from ASCII.ascii_ballon_or import ascii_ballon_or
from OUTILS.combat import modifier_note
from OUTILS.football import ajouter_trophee

#   s'il a la note, les trophées et la réputation necessaire,le joueur soulève la coupe et gagne le Ballon d'or

def page36(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    ascii_trophee()
    print("Vous soulevez la coupe devant vos supporters !")
    ajouter_trophee(gameState, gameState["competition"] + " avec " + gameState["club"])
    note_ok = modifier_note(gameState, +2)

    if gameState["note_générale"] >= 86 and len(gameState["trophees"]) >= 3 and gameState["reputation"] >= 60:
        ascii_ballon_or()
        print("Quelques mois plus tard, à Paris : « Le Ballon d'or est attribué à...", gameState["nom"], "! »")
        ajouter_trophee(gameState, "Ballon d'or")
    else:
        print("Vous terminez dans le top 10 du Ballon d'or.")
    res = 37

    if note_ok == False:
        res = -1
    return res
