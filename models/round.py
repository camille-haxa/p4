class round:

    '''Un match unique doit être stocké sous la forme d'un tuple contenant
    deux listes, chacune contenant deux éléments : un joueur et un score.
    Les matchs doivent être stockés sous forme de liste dans l'instance
    du tour auquel ils appartiennent.
    En plus de la liste des matchs,
    chaque instance du tour doit contenir un nom.
    Actuellement, nous appelons nos tours "Round 1", "Round 2", etc.
    Elle doit également contenir
    un champ Date et heure de début et un champ Date et heure de fin,
    qui doivent tous deux être automatiquement remplis
    lorsque l'utilisateur crée un tour et le marque comme terminé.'''

    def __init__(self, round_name, match_list, start_date, start_time,
                 end_date, end_time):
        self.round_name = round_name
        self.match_list = match_list
        self.start_date = start_date
        self.start_time = start_time
        self.end_date = end_date
        self.end_time = end_time
