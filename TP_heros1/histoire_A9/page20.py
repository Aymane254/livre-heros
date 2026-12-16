from OUTILS.combat import modifier_note
from OUTILS.football import modifier_reputation

#  à sa présentation, le joueur doit trouver le mot « Ballon d'or » en 3 essais pour gagner en réputation, avec un indice à chaque erreur.
def page20(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    attendu: str = "ballondor"         
    indice: str = ""
    essais: int = 3
    trouve: bool = False

    print("Conférence de presse de présentation à", gameState["club"] + ".")
    print("Un journaliste vous lance un défi : « Quel trophée individuel rêvez-vous de gagner ici ? »")
    print("Vous avez 3 essais pour donner le nom exact du trophée.")

    while essais > 0 and not trouve:
        reponse: str = input("Votre réponse : ").lower().strip()
        mot: str = ""
        for lettre in reponse:
            if lettre != " " and lettre != "'":
                mot = mot + lettre
        if mot == attendu:
            trouve = True
        else:
            essais = essais - 1
            indice = ""
            for i in range(len(attendu)):
                if i < 3 - essais:
                    indice = indice + attendu[i]
                else:
                    indice = indice + "_"
            print("Raté ! Indice :", indice, "- il reste", essais, "essai(s).")

    if trouve:
        print("« Le BALLON D'OR ! » La salle applaudit : le club vient de recruter un gagnant.")
        modifier_reputation(gameState, +5)
        note_ok = modifier_note(gameState, +1)
    else:
        print("C'était le Ballon d'or... Les journalistes se moquent de vous dès le premier jour.")
        modifier_reputation(gameState, -3)
    res = 21

    if note_ok == False:
        res = -1
    return res