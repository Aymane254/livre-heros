from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, changer_club, gagner_argent, chance
# le joueur négocie sa prime avec le président, dans une boucle while qui s'arrête à l'accord ou quand la patience du president est épuisée.

def page19(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True
    offre: dict = gameState["offre"]
    prime: int = (gameState["note_générale"] - 60) * 100000  
    patience: int = 3                  
    accord: bool = False
    garantie: bool = False            

    print("Bureau du président de", offre["nom"] + ".")
    while accord == False and patience > 0:
        millions: float = round(prime / 1000000, 2)           
        print("Le club vous propose une prime de", millions, "million(s) d'euros. Patience du président :", patience)
        print("1 - Accepter")
        print("2 - Demander plus d'argent")
        print("3 - Accepter la moitié contre une place de titulaire garantie")
        choix: str = demander_choix("> ", ["1", "2", "3"])
        if choix == "1":
            accord = True
        elif choix == "2":
            patience = patience - 1
            if chance(50):
                prime = prime + prime // 5
                print("Le président soupire... et accepte d'augmenter de 20 %.")
            else:
                print("Le président refuse et commence à s'agacer.")
        elif choix == "3":
            prime = prime // 2
            garantie = True
            accord = True

    if accord:
        changer_club(gameState, offre["nom"], offre["ligue"])
        gagner_argent(gameState, prime)
        if garantie:
            print("Vous serez titulaire : le coach l'a promis devant le président.")
            note_ok = modifier_note(gameState, +2)
    else:
        print("Le président met fin aux discussions. Le transfert est annulé, vous restez à", gameState["club"] + ".")

    if accord and gameState["ligue"] != "Ligue 1" and gameState["ligue"] != "Ligue 2":
        res = 20
    else:
        res = 21

    if note_ok == False:
        res = -1
    return res