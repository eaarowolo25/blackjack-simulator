import random

class Card:
    def __init__(self, suit, rank, value):
        self.suit = suit      # 'Spade', 'Heart', etc.
        self.rank = rank      # '2', 'K', 'A', etc.
        self.value = value    # 2-11 for blackjack math

    def __repr__(self):
        return f"{self.rank} of {self.suit}"

class Deck:
    def __init__(self):
        suits = {'Spades': 'Spade', 'Hearts': 'Hearts', 'Clovers': 'Clover', 'Diamonds': 'Diamond'}
        ranks = {
            '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, 
            '7': 7, '8': 8, '9': 9, '10': 10, 
            'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11
        }
        
        # Build a 52-card deck where every card object carries its own metadata
        self.remaining_deck = [
            Card(suit_name, rank_name, rank_value)
            for suit_name in suits.values()
            for rank_name, rank_value in ranks.items()
        ]

class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.hand = []
        self.wins = []
    
    def initial_card(self, deck):
        drawn_card = deck.remaining_deck.pop()
        self.score += drawn_card.value
        self.hand.append(drawn_card)

    def hit(self, deck):
        print(f'{self.name} has requested a card')

        drawn_card = deck.remaining_deck.pop()

        print(f'{self.name} has received a {drawn_card}')
        
        self.score += drawn_card.value

        self.hand.append(drawn_card)
        print(f'{self.name} Current score is: {self.score}')

    def stand(self, deck):
        print(f'{self.name} stands with a score of {self.score}')
    
class Strategy(Player):
    def random_strategy(self, deck):
        if self.score < 21:
            self.hit(deck)
            return "hit"
    
    def basic_strategy(self, deck, dealer_upcard_value):
        if self.score > 17:
            self.stand(deck)
            return "stand"
        elif 12 <= self.score <= 16:
            if dealer_upcard_value < 6:
                self.stand(deck)
                return "stand"
            else:
                self.hit(deck)
                return "hit"
        else:
            self.hit(deck)
            return "hit"
    
    def under_17(self, deck):
        if self.score < 17:
            self.hit(deck)
            return "hit"
        else:
            return "stand"
       
class Dealer:
    def __init__(self):
        self.name = "The Dealer"
        self.hand = []
        self.score = 0
    
    def shuffle(self, deck):
        random.shuffle(deck.remaining_deck)
        print(f'{self.name} has shuffled the deck')
    
    def give_cards(self, other_player, deck):
        drawn_card = deck.remaining_deck.pop()

        other_player.hand.append(drawn_card)
        other_player.score += drawn_card.value
    
    def reveal_card(self, deck):
        drawn_card = deck.remaining_deck.pop()

        self.score += drawn_card.value
        self.hand.append(drawn_card)
        print(f'{drawn_card}')
    
    def strategy(self, deck):
        if self.score < 17:
            self.give_cards(self, deck)


        

# Usage

def game(player_name=None):

    if player_name is None:
        player_name = input("Enter Player Name: ")
    
    game_deck = Deck()
    dealer = Dealer()
    player_one = Strategy(player_name)

    dealer.shuffle(game_deck)

    # 1. Initial Deal
    dealer.give_cards(dealer, game_deck)  # Dealer's hidden/first card
    dealer_upcard = dealer.hand[0].value

    dealer.give_cards(player_one, game_deck)
    dealer.give_cards(player_one, game_deck)
    
    dealer.give_cards(dealer, game_deck)  # Dealer's second card

    # 2. Player's Turn Loop
    while player_one.score < 21:
        action = player_one.under_17(game_deck)
        if action == "stand":
            break

    # Check if player busted
    if player_one.score > 21:
        return "dealer win"  # Player busts = automatic loss

    # 3. Dealer's Turn Loop (Only runs if player didn't bust)
    while dealer.score < 17:
        dealer.strategy(game_deck)

    # Check if dealer busted
    if dealer.score > 21:
        return "player win"

    # 4. Compare Scores if nobody busted
    if player_one.score > dealer.score:
        return "player win"
    elif player_one.score < dealer.score:
        return "dealer win"
    else:
        return "push"


def simulation_run(num_game=10000):
    player_wins = 0
    dealer_wins = 0
    pushes = 0

    for _ in range(num_game):
        result = game(player_name="simulation_bot")

        if result == "player win":
            player_wins += 1
        elif result == "dealer win":
            dealer_wins += 1
        elif result == "push":
            pushes += 1
    
    print(f'Total Simulation: {num_game}')
    print(f'Player Wins: {player_wins}. Probability of Player Win: {((player_wins/num_game)*100):.2f}%')
    print(f'Dealer wins: {dealer_wins}. Probability of Dealer Wins: {((dealer_wins/num_game)*100):.2f}%')
    print(f'Pushes: {pushes}. Probability of a draw: {((pushes/num_game)*100):.2f}%')

if __name__ == "__main__":
    simulation_run(10000)