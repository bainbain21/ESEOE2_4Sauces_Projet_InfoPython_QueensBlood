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
        self.passes = 0     # in rules, when both player passes the games end
        
        
        # initiate the board at start, one pawn on each side of player
        for r in range(len(self.grid)):
            self.grid[r][0] = Tile(1, 1)
            self.grid[r][-1] = Tile(2, 1)



    def start(self):
        """
            Start the game :
                - shuffle cards deck
                - give player their hands
        """
        
        for player in self.players:
            player.deck.shuffle()
            
            for _ in range(5):
                player.draw_card()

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
    

    def playable_tiles(self, player, card):
        """
            Used for playable tiles for discord bot
        """
        
        play_tiles = []
        
        for row in range(3):
            for col in range(5):
                
                if self.canplay(player, card, row, col):
                    play_tiles.append((row, col))
        
        return play_tiles


    
    def play_card(self, player, card, row, col):
        """
            - check if you can play card on the tile
            - put card down on the tile
            - take it off player hand
            - apply pattern of card
        """
        
        # verify if actual player is the one allowed to play
        if player != self.players[self.curr_player]:
            return False
    
        if not self.canplay(player, card, row, col):
            return False
        
        if card not in player.hand.cards:
            return False
        
        # put the card to the tile and remove from hand
        self.grid[row][col].card = card
        player.hand.cards.remove(card)
        
        self.apply_pattern(player, card, row, col)
        
        self.passes = 0
        
        return True
    
    
    def apply_pattern(self, player, card, row, col):
        """
            - Apply pattern of card to the board
            - Place pawn to tiles next to it
        """
        
        for dr, dc in card.pattern:
            # dr and dc are the position of tiles that are affected by the cards
            # basically, it loop and take position relatively to the card and apply the 'offset'
            # to create effect
            new_row = row + dr
            new_col = col + dc

            # if outside the board skip it
            if not (0 <= new_row < 3 and 0 <= new_col < 5):
                continue
            
            tile = self.grid[new_row][new_col]

            # dont forget to add pawn to adjacdnt tiles
            tile.add_pawn(player.number)
            
            
    def calc_lane_powr(self, row, player):
        """
            calculate the power lane (used to find who is winning)
        """
        
        power = 0
        
        for tile in self.grid[row]:
            # check each tile of the x row
            
            if tile.player == player.number and tile.card is not None:
                # check if the tile belongs to the player and if it has a card
                
                power += tile.card.power
                
        return power
    
    
    
    def lane_power(self, row):
        """
            calculate lane power
        """
        p1_power = self.calc_lane_powr(row, self.players[0])
        p2_power = self.calc_lane_powr(row, self.players[1])
        
        return p1_power, p2_power
    
    
    
    def next_turn(self):
        """
            next turn player, simply 1 - actual player
            Ex :
                P1 = 0
                P2 = 1
                actual turn : Player = 1 so (P2) play
                next turn (function)  : Player = 1 - 1 = 0 so (P1) play
        """
        self.curr_player = 1 - self.curr_player
    
    def pass_turn(self):
        """
            Pass turn, no card to play
            add 
        """
        self.next_turn()
        self.passes += 1
        
    
    
    def winner_lane(self, row):
        """
            check who is the winner on each row 
        """
        
        p1_power, p2_power = self.lane_power(row)
        
        if p1_power > p2_power:
            return self.players[0]
        
        
        elif p2_power > p1_power:
            return self.players[1]
        
        return None
    
    
    
    def calc_scores(self):
        """
            Real rules to calculate the final scores
            Loop:
                - check each row 
                - who win the lane
                - power of winner
        """
        
        scores = [0, 0]
        
        for row in range(3):
            
            p1_power, p2_power = self.lane_power(row)
            lane_winner = self.winner_lane(row)
            
            if lane_winner == self.players[0]:
                scores[0] += p1_power
                
            elif lane_winner == self.players[1]:
                scores[1] += p2_power
        
        return scores
    
    
    def winner(self):
        """
            Calc real winner
        """
        
        scores = self.calc_scores()
        
        if scores[0] > scores[1]:
            return self.players[0]
        
        elif scores[1] > scores[0]:
            return self.players[1]
        
        return None # draw
    
    def game_over(self):
        """
            Game over when both player passes their turn
        """
        
        return self.passes >= 2
    
    
    # funct to display in terminal for debug and test
    def display_board(self):
        """
            funct to display in terminal for debug and test
        """
        for row in self.grid:
            line = []
            
            for tile in row:
                
                if tile.card is not None:
                    line.append(f"P{tile.player}:{tile.card.name}")
                    
                elif tile.player is not None:
                    line.append(f"P{tile.player}:pawns({tile.pawns})")
                    
                else:
                    line.append("EMPTY")
                    
            print(" | ".join(line))
            


class Tile:
    def __init__(self, player=None, pawns=0, card=None):
        self.player = player
        self.pawns = pawns
        self.card = card
    
    def add_pawn(self, player_nbr):
        """
            add pawns to the tile for the choosen player
        """
        
        if self.player is None:
            # new tile w/o any pawns
            self.player = player_nbr
            self.pawns = 1
        
        elif self.player == player_nbr:
            # if the tile is already owned by the player
            self.pawns += 1
            
        else:
            # or else nothing 
            return False
        
        return True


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
    def __init__(self, name, cost, power, pattern, effect=None):
        self.name = name
        self.cost = cost  # cost of each card (pawns) 1, 2, 3, or "replace" for card that replace one
        self.power = power  # what will matter to win a lane
        self.pattern = pattern  # pattern of effect [(dr, dc), ...]
        self.effect = effect    # all different effect a card can have... by default None
    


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
cards1 = [Card("CARD_P1", 1, 1, [(0, 1)]) for _ in range(15)]
cards2 = [Card("CARD_P2", 1, 1, [(0, 1)]) for _ in range(15)]

# deck contain a list of cards and the player
deck1 = Deck(cards1, 1)
deck2 = Deck(cards2, 2)
# ---------------------------------------------------------------

# each players have their decks
# theirs hands will be given via the start_game function inside Board class
player1 = Player(1, deck1)
player2 = Player(2, deck2)

players = [player1, player2]




def game_loop(board):
    """
        game loop engine
    """
    
    board.start()
    
    while not board.game_over():
        player = board.players[board.curr_player]
    
    scores = board.calc_scores()
    winner = board.winner()
    
    # need to check if theres a winner or draw
    if winner:
        print("Winner : ", winner)
        
    else:
        print("Draw")
    
    
    
    
    


# ---------------------------   INIT THE GAME   ---------------------------

game_board = Board(players)

game_loop(game_board)