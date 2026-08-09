import random

# -----------------------------
# Create the deck
# -----------------------------

cards = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 10,
    "Q": 10,
    "K": 10,
    "A": 11
}

deck = list(cards.keys()) * 4


# -----------------------------
# Calculate hand score
# -----------------------------

def calculate_score(hand):

    score = 0
    aces = 0

    for card in hand:
        score += cards[card]

        if card == "A":
            aces += 1

    # Convert Ace from 11 to 1 if necessary
    while score > 21 and aces > 0:
        score -= 10
        aces -= 1

    return score


# -----------------------------
# Display cards
# -----------------------------

def show_hand(name, hand, hide_first=False):

    if hide_first:
        print(f"{name}: ['?', {', '.join(hand[1:])}]")
    else:
        print(f"{name}: {hand}")

        print(f"Score: {calculate_score(hand)}")


# -----------------------------
# Play game
# -----------------------------

while True:

    print("\n" + "=" * 45)
    print("           🃏 BLACKJACK")
    print("=" * 45)

    # Shuffle deck
    random.shuffle(deck)

    # Create player and dealer hands
    player = []
    dealer = []

    # Deal two cards each
    player.append(deck.pop())
    dealer.append(deck.pop())
    player.append(deck.pop())
    dealer.append(deck.pop())

    # Show starting hands
    print("\nYour cards:")
    show_hand("Player", player)

    print("\nDealer cards:")
    show_hand("Dealer", dealer, hide_first=True)

    # -----------------------------
    # Player's turn
    # -----------------------------

    while True:

        player_score = calculate_score(player)

        if player_score > 21:
            print("\n💥 BUST!")
            print(f"Your score: {player_score}")
            break

        if player_score == 21:
            print("\n🎯 BLACKJACK!")
            break

        print("\nWhat do you want to do?")
        print("1. Hit")
        print("2. Stand")

        choice = input("Enter choice: ")

        if choice == "1":

            new_card = deck.pop()
            player.append(new_card)

            print(f"\n🃏 You received: {new_card}")

            show_hand("Player", player)

        elif choice == "2":

            print("\n✋ You chose Stand.")
            break

        else:
            print("❌ Invalid choice.")

    # -----------------------------
    # Check player bust
    # -----------------------------

    player_score = calculate_score(player)

    if player_score > 21:

        print("\n🏆 Dealer Wins!")

    else:

        # -----------------------------
        # Dealer's turn
        # -----------------------------

        print("\n" + "-" * 40)
        print("🤵 DEALER'S TURN")
        print("-" * 40)

        show_hand("Dealer", dealer)

        dealer_score = calculate_score(dealer)

        # Dealer must hit until score is 17+
        while dealer_score < 17:

            new_card = deck.pop()
            dealer.append(new_card)

            print(f"\nDealer draws: {new_card}")

            dealer_score = calculate_score(dealer)

            show_hand("Dealer", dealer)

        # -----------------------------
        # Determine winner
        # -----------------------------

        print("\n" + "=" * 40)
        print("           RESULT")
        print("=" * 40)

        print(f"Your score:   {player_score}")
        print(f"Dealer score: {dealer_score}")

        if dealer_score > 21:
            print("\n💥 Dealer Bust!")
            print("🎉 YOU WIN!")

        elif player_score > dealer_score:
            print("\n🎉 YOU WIN!")

        elif player_score < dealer_score:
            print("\n😔 DEALER WINS!")

        else:
            print("\n🤝 DRAW!")

    # -----------------------------
    # Play again
    # -----------------------------

    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        print("\n👋 Thanks for playing Blackjack!")
        break