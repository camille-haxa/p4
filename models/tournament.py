class Tournament:

    '''Chaque tournoi doit contenir au moins les informations suivantes :
    ● nom ;
    ● lieu ;
    ● date de début et de fin ;
    ● nombre de tours – réglez la valeur par défaut sur 4 ;
    ● numéro correspondant au tour actuel ;
    ● une liste des tours ;
    ● une liste des joueurs enregistrés ;
    ● description pour les remarques générales du directeur du tournoi.'''

    def __init__(self, tournament_name, start_date, end_date,
                 number_of_rounds, actual_round_number, rounds_list,
                 registered_players, description):
        self.tournament_name = tournament_name
        self.start_date = start_date
        self.end_date = end_date
        self.number_of_rounds = number_of_rounds
        self.actual_round_number = actual_round_number
        self.rounds_list = rounds_list
        self.registered_players = registered_players
        self.description = description

    '''Un tournoi a un nombre de tours défini'''
