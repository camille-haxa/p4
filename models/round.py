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

    '''Chaque tour est une liste de matchs'''
    '''Chaque match consiste en une paire de joueurs'''
    '''À la fin du match, les joueurs reçoivent
        des points selon leurs résultats.
        ○ Le gagnant reçoit 1 point.
        ○ Le perdant reçoit 0 point
        ○ match nul, 0,5 points par joueur'''


'''Au début du premier tour, mélangez tous les joueurs de façon aléatoire.'''
'''Chaque tour est généré dynamiquement en fonction des résultats des joueurs
dans le tournoi en cours.
○ Triez tous les joueurs en fonction de leur nombre total de points dans le
tournoi.
○ Associez les joueurs dans l’ordre (le joueur 1 avec le joueur 2, le joueur 3
avec le joueur 4 et ainsi de suite.)
○ Si plusieurs joueurs ont le même nombre de points, vous pouvez les choisir
de façon aléatoire.
○ Lors de la génération des paires, évitez de créer des matchs identiques
(c’est-à-dire les mêmes joueurs jouant plusieurs fois l’un contre l’autre).
■ Par exemple, si le joueur 1 a déjà joué contre le joueur 2,
associez-le plutôt au joueur 3.'''
'''Mettez à jour les points de tous les joueurs après chaque tour et répétez le
processus de triage et d’association jusqu'à ce que le tournoi soit terminé.'''
