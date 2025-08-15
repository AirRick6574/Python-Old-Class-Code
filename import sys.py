import sys

def show_top_card(cards):
    """Reveals the top card of a stack, without changing the stack.

    Parameters:
        cards (list): stack of cards
    
    Returns:
        A card (or None if the stack is empty)
    """
    pass


def get_top_card(cards):
    """Removes the top card of a stack and returns it.

    Parameters:
        cards (list): stack of cards
    
    Returns:
        A card (or None if the stack is empty)
    """
    return cards.pop()
    


def add_card_to_discard(card, desert):
    """Adds a card to the top of the discard pile.

    Parameters:
        card (int): a card
        discard (list): stack of cards
    
    Returns: None
    """
   discard.append(card)


def check_racko(rack):
    """Checks if Rack-O has been achieved.

    Parameters:
        rack (list): ordered hand of cards
    
    Returns: True if "Racko-O", otherwise False
    """
    pass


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
    index = hand.index(cardToBeReplaced)
    hand[index] = newCard
    add_card_to_discard(cardToBeReplaced)


def play_hand(rack, deck, discard):
    """Plays a single hand of Racko. See input/output in documentation.

    Parameters:
        rack (list): the player's hand
        deck (list): the deck used to draw new cards
        discard (list): the deck used for the discard pile
    
    Returns:
        True if Racko is achieved, otherwise False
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
    pass


if __name__ == '__main__':
    deck =[8, 3, 2, 4]
    human_hand = [5, 1, 7, 6]
    discard = []
    top_card = get_top_card (deck)
    add_card_to_discard(top_card, discard)

    while True:
        print ("deck:")
        print (deck)
        print("discard pile:")
        print (discard)
        print("Your current hand:")
        print (human_hand)
        top_discard = get_top_card(discard)
        print("Do you want this discard card:", top_discard)
        choice = str(input("Enter yes or no:"))
        if choice == "yes":
            card_number = int(input("Enter the number of the card you want to kick out: "))
            find_and_replace(top_discard, card_number, human_hand, discard)
            print("Your new hand is:")
            print (human_hand)

