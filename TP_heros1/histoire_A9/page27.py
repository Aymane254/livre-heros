from OUTILS.combat import modifier_note
from OUTILS.football import demander_choix, changer_club, modifier_reputation


#  En Arabie saoudite, le joueur gagne beaucoup mais baisse de niveau ; il choisit entre rentrer en Europe ou rester.


def page27(gameState: dict) -> int:
    res: int = -2
    note_ok: bool = True

    print("Riyad. Villa avec piscine, voiture de luxe offerte, 40 degrés à l'ombre.")
    print("Le niveau du championnat est plus faible : vous perdez un peu en intensité.")
    note_ok = modifier_note(gameState, -3)
    modifier_reputation(gameState, -5)
    print("Six mois plus tard, votre agent vous appelle :")
    print("« Un club européen veut te récupérer en prêt dès janvier. On fait quoi ? »")
    print("1 - Retourner en Europe, à Monaco, pour jouer la Coupe du monde en forme")
    print("2 - Rester en Arabie saoudite et profiter")
    choix: str = demander_choix("> ", ["1", "2"])

    if choix == "1":
        changer_club(gameState, "Monaco", "Ligue 1")
        note_ok = modifier_note(gameState, +2)
        res = 29
    elif choix == "2":
        print("Vous restez au soleil. Le sélectionneur ne vous appelle plus...")
        gameState["selection"] = ""
        res = 31

    if note_ok == False:
        res = -1
    return res
