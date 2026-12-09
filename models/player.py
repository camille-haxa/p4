#!/usr/bin/env python3

class Player:

    def __init__(self, last_name, first_name, birth_date):
        self.last_name = last_name
        self.first_name = first_name
        self.birth_date = birth_date

    def __repr__(self):

        return f"Player(nom='{self.last_name}', prénom='{self.first_name}')"


# tests
player_ada = Player("Lovelace", "Ada", "1815/12/10")
print(f"date de naissance: {player_ada.birth_date}")
print(player_ada)
