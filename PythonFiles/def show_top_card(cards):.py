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


def play_hand(rack, deck, discard):
    """
    Plays a single hand of Racko. See input/output in documentation.

    Parameters:
        rack (list): the player's hand
        deck (list): the deck used to draw new cards
        discard (list): the deck used for the discard pile
    
    Returns:
        True if Racko is achieved, otherwise False
    """
    """
    # show the top card in the discard
    # print it for the user
    # ask the user if they want it
    # if they said 'yes' / I want the discard
        # get the top card from the discard
        # ask the user for the card (number) they want to kick out
        # modify the user's rack accordingly        
    # else, if they said 'no' / I don't want the discard
        # get the top card from deck
        # print it for the user
        # ask the user if they want it
        # if they said 'yes' / I want the draw card
            # ask the user for the card (number) they want to kick out
            # modify the user's rack accordingly
        # else, if they said 'no' / I don't want the draw card
            # add the draw card to the discard
        # otherwise (not 'yes' or 'no') error and exit
    # otherwise (not 'yes' or 'no') error and exit
    """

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
        



if __name__ == '__main__':
    """Plays a hand of Racko interactively, with a small sample deck"""

    # A draw deck, for testing
    deck = [8, 3, 2, 4]

    # A rack for the user, for testing
    my_hand = [5, 1, 7, 6]

    # An empty discard pile
    discard = []

    # To start, take thwe top of the deck and out it on the discard
    discard_card = get_top_card(deck)
    add_card_to_discard(discard_card, discard)

    while True:
        print('-'*50)
        print('Deck:', deck)
        print('Discard pile:', discard)
        print('Your current rack is:', my_hand)

        play_hand(my_hand, deck, discard)
        print('Your new rack is:', my_hand)

        if len(deck) == 0:
            print("\nWOAH! Deck is empty. Exiting")
            exit(1)
        elif (check_racko(my_hand) == True):
             print("\nYou got Racko-O!")
             exit(0)


