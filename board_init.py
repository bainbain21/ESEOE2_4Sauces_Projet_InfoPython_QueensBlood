import random


# le plateau, les deux joueurs, le tour en cours, poser une carte, appliquer le motif, calculer les lignes gagnées. C'est la classe qui relie tout.


class Board:
    # 5
    # 3 lanes
    def __init__(self, players, round=1):
        self.grid = [[Tile() for _ in range(5)] for _ in range(3)]
        self.players = players  # list player
        self.curr_player = 0  # 0 or 1 for which player
        self.round = round

        # initiate the board at start, one pawn on each side of player
        for r in range(len(self.grid)):
            self.grid[r][0] = Tile(1, 1)
            self.grid[r][-1] = Tile(2, 1)



    # verify if you can play on it, (if card alr placed / pawns needed right)
    def canplay(self, player, card, row, col):
        """
            multiple if (without else) bc each condition need
            to be filled exactly or the player couldnt play
        """
        tile = self.grid[row][col]
        
        # check if the tile  belong to the player 
        if tile.player != player.number:
            return False
        
        # chekc if the tile doesnt already contained a card
        if tile.card is not None:
            return False
        # check if card cost equal or under the number of pawns on the card then return finaly true
        return tile.pawns >= card.cost
    
    def play_card(self, player, card, row, col):
        """
            - check if you can play card
            - put card down on the tile
            - take it off player hand
        """
        
        if canplay(player, card, row, col):
            player.hand.remove(card.index())
            


class Tile:
    def __init__(self, player=None, pawns=0, card=None):
        self.player = player
        self.pawns = pawns
        self.card = card


class Hand:
    def __init__(self, player):
        self.cards = []
        self.player = player

    def add(self, card):
        if card:
            self.cards.append(card)

    def remove(self, index):
        return self.cards.pop(index) if 0 <= index < len(self.cards) else None


class Player:
    # number is the player number
    def __init__(self, number, deck):
        self.number = number
        self.deck = deck
        self.hand = Hand(number) # 

    def draw_card(self):
        self.hand.add(self.deck.draw())


class Card:
    def __init__(self, name, cost, power, pattern):
        self.name = name
        self.cost = cost  # cost of each card (pawns) 1, 2, 3, or "replace" for card that replace one
        self.power = power  # what will matter to win a lane
        self.pattern = pattern  # pattern of effect [(dr, dc), ...]
    
    


class Deck:
    def __init__(self, cards, player):
        self.cards = list(cards)
        self.player = player

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop() if self.cards else None


# ---------------------------------------------------------------
#   Name  cost/Power/ pattern
cards1 = [Card("Test", 1, 1, [(0, 1)]) for _ in range(15)]
cards2 = [Card("Test", 1, 1, [(0, 1)]) for _ in range(15)]

# deck contain a list of cards and the player
deck1 = Deck(cards1, 1)
deck2 = Deck(cards2, 2)
# ---------------------------------------------------------------

player1 = Player(1, deck1)
player2 = Player(2, deck2)

players = [player1, player2]
game_board = Board(players)








