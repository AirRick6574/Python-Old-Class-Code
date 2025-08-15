import random

def show_top_card(cards):
    """Reveals the top card of a stack, without changing the stack.

    Parameters:
        cards (list): stack of cards
    
    Returns:
        A card (or None if the stack is empty)
    """
    if not cards: 
        return None
    
    else:
        return cards[-1]

def get_top_card(cards):
    """Removes the top card of a stack and returns it.

    Parameters:
        cards (list): stack of cards
    
    Returns:
        A card (or None if the stack is empty)
    """
    if cards:
        return cards.pop()
    else:
        return None

def add_card_to_discard(card, discard):
    """Adds a card to the top of the discard pile.

    Parameters:
        card (int): a card
        discard (list): stack of cards
    
    Returns: None
    """
    discard.append(card)

    pass

def check_racko(rack):
    """Checks if Rack-O has been achieved.

    Parameters:
        rack (list): ordered hand of cards
    
    Returns: True if "Racko-O", otherwise False
    """
    # Check if the rack is in ascending order
    for i in range(1, len(rack)):
        if rack[i] < rack[i - 1]:
            return False
    return True

def find_and_replace(newCard, cardToBeReplaced, rack, discard):
    """Takes in a new card and finds the card that needs to
    be replaced and replaces it

    Parameters:
        newCard (int): a card
        cardToBeReplaced (int): the card from the hand to be replaced
        rack (list): ordered hand of cards
        discard (list): stack of cards
    
    Returns: True if successful, otherwise False
    """
    if cardToBeReplaced in rack:
        index_num = rack.index(cardToBeReplaced)
        rack[index_num] = newCard
        discard.append(cardToBeReplaced)

        return True
    else:
        return False


'''
 *****************************************************************************
 **
 ** Implement the functions below - Checkpoint B
 **
 *****************************************************************************
'''

def shuffle(card_pile):
    """Shuffles the pile of cards.

    Parameters:
        card_pile (list): draw deck or discard pile

    Returns: None
    """
    random.shuffle(card_pile)
    pass


def replace_deck(discard):
    """Shuffle the discard pile and use it as the new draw deck. 

    Parameters:
        discard (list): the current discard pile

    Returns:
       two lists: the new draw deck and the new discard pile
    """
    random.shuffle(discard)
    new_draw_deck = discard

    discard_temp_card = discard.pop(-1)
    new_discard_pile = []
    new_discard_pile.append(discard_temp_card)

    return new_draw_deck, new_discard_pile



def deal_initial_hands(deck, rack_size):
    """Deals inital hands to two players. 
    Cards are dealt one at a time, alternating. Player 2 gets the first card.

    Parameters:
        deck (list): the draw deck
        rack_size (int): the number cards to deal to each player

    Returns:
       two lists: the racks for Player 1 and Player 2
    """
    player1_rack = []
    player2_rack = []

    for i in range(rack_size*2):
        if i % 2 == 0:
            player2_rack.append(deck.pop())
        else:
            player1_rack.append(deck.pop())

    return player1_rack, player2_rack

    pass

def play_hand(rack, deck, discard, mode='interactive'):
    """Plays a single hand of Racko. See input/output in documentation.

    Parameters:
        rack (list): the player's hand
        deck (list): the deck used to draw new cards
        discard (list): the deck used for the discard pile
        mode (str): either 'interactive' or 'random' mode
    
    Returns: None
    """

    if mode == 'interactive':
        show_card = show_top_card(discard)
        print("The top discard card is ", discard[-1])

        QuestionYN = (input("Do you want it? (yes or no): "))

        if QuestionYN.lower() == "yes": 
            new_card = get_top_card(discard)
            
            Card_num = input("Enter the card in your rack to discard: ")
            

            if int(Card_num) in rack:
                find_and_replace(new_card, rack[rack.index(int(Card_num))], rack, discard)
                

            else:
                print("Error: invalid card.")
                exit()

        elif QuestionYN.lower() == "no":
            top_card = show_top_card(deck)
            print("The card from the deck is ", top_card)
            QuestionYN_sub = (input("Do you want it? (yes or no): "))

            if QuestionYN_sub.lower() == "yes":
                new_card = get_top_card(deck)
                Card_num = input("Enter the number of the card you want to kick out: ")

                if int(Card_num) in rack:
                    find_and_replace(new_card,rack[rack.index(int(Card_num))],rack , discard)

                else:
                    print("Error: invalid card.")
                    exit()

            elif QuestionYN_sub.lower() == "no":
                new_card = get_top_card(deck)
                add_card_to_discard(new_card, discard)
                

            else:
                print("Error: choice can be only yes or no.")
                exit()
                

        elif "no" not in QuestionYN_sub and "yes" not in QuestionYN_sub:
                exit()
            

    elif mode == 'random':
        if show_top_card(discard):
            if random.choice(['yes', 'no']) == 'yes':
                new_card = get_top_card(discard)
                card_to_replace = random.choice(rack)
                find_and_replace(new_card, card_to_replace, rack, discard)
            else:
                if show_top_card(deck):
                    new_card = get_top_card(deck)
                    card_to_replace = random.choice(rack)
                    find_and_replace(new_card, card_to_replace, rack, discard)
                else:
                    new_card = get_top_card(deck)
                    add_card_to_discard(new_card, discard)
        else:
            if show_top_card(deck):
                new_card = get_top_card(deck)
                card_to_replace = random.choice(rack)
                find_and_replace(new_card, card_to_replace, rack, discard)
            else:
                new_card = get_top_card(deck)
                add_card_to_discard(new_card, discard)


if __name__ == '__main__':
    """Plays a two-player game of Racko with a human and computer player"""

    random.seed(26)

    num_cards = 9  # 9, 12, 60
    rack_size = 3  # 3, 4, 10

    # A draw deck
    deck = list(range(1, num_cards+1))

    shuffle(deck)

    # deal initial hands
    human_hand, computer_hand = deal_initial_hands(deck, rack_size)

    # An empty discard pile
    discard = []

    # To start, take the top of the deck and put it on the discard
    discard_card = get_top_card(deck)
    add_card_to_discard(discard_card, discard)

    while not check_racko(human_hand) and not check_racko(computer_hand):
        print('-'*50)
        print('Deck:', deck)
        print('Discard pile:', discard)
        
        print('Your current rack is:', human_hand)
        print('Computer rack is:', computer_hand)

        play_hand(human_hand, deck, discard, mode='interactive')
        print('Your new rack is:', human_hand)

        if len(deck) == 0:
            print(" \nHuman:  Deck is empty. Shuffling discard pile.")
            deck, discard = replace_deck(discard)
        elif check_racko(human_hand):
            break

        play_hand(computer_hand, deck, discard, mode='random')
        print('Computer rack is:', computer_hand)

        if len(deck) == 0:
            print(" \nComputer:  Deck is empty. Shuffling discard pile.")
            deck, discard = replace_deck(discard)

    if check_racko(human_hand):
        print("HUMAN WINS! with hand of", human_hand)
    else:
        print("COMPUTER WINS! with hand of", computer_hand)

"""
pass

        show_card = show_top_card(discard)
        print("The top discard card is ", discard[-1])

        QuestionYN = (input("Do you want it? (yes or no): "))

        if QuestionYN.lower() == "yes": 
            new_card = get_top_card(discard)
            
            Card_num = input("Enter the card in your rack to discard: ")
            

            if int(Card_num) in rack:
                find_and_replace(new_card, rack[rack.index(int(Card_num))], rack, discard)
                

            else:
                print("Error: invalid card.")
                exit()

        elif QuestionYN.lower() == "no":
            top_card = show_top_card(deck)
            print("The card from the deck is ", top_card)
            QuestionYN_sub = (input("Do you want it? (yes or no): "))

            if QuestionYN_sub.lower() == "yes":
                new_card = get_top_card(deck)
                Card_num = input("Enter the number of the card you want to kick out: ")

                if int(Card_num) in rack:
                    find_and_replace(new_card,rack[rack.index(int(Card_num))],rack , discard)

                else:
                    print("Error: invalid card.")
                    exit()

            elif QuestionYN_sub.lower() == "no":
                new_card = get_top_card(deck)
                add_card_to_discard(new_card, discard)
            

            
            else:
                print("Error: choice can be only yes or no.")
                exit()
            

        elif "no" not in QuestionYN_sub and "yes" not in QuestionYN_sub:
                exit()
            

"""