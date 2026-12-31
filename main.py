while True:
    choice = input("Do you want to play or exit? (play/exit): ").strip().lower()
    if choice in ("play", "exit"):
        break
    print("Please enter 'play' or 'exit'.\n")

if choice == "exit":
    print("Goodbye!")
else:
    player1 = input("Enter the name of player 1: ").strip()
    while not player1:
        player1 = input("Player 1 name cannot be empty: ").strip()

    player2 = input("Enter the name of player 2: ").strip()
    while not player2:
        player2 = input("Player 2 name cannot be empty: ").strip()

    players = [player1, player2]
    scores = [0, 0]
    questions = [
        ("Who is the best actor in the world?", ["Leonardo DiCaprio", "Denzel Washington", "Meryl Streep", "Tom Hanks"], "A"),
        ("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], "C"),
        ("How many continents are there?", ["5", "6", "7", "8"], "C")
    ]

    for i, (question, options, answer) in enumerate(questions):
        current_player = i % 2
        print(f"\n{players[current_player]}'s turn:")
        print(question)
        for j, option in enumerate(options):
            print(f"{chr(65 + j)}. {option}")
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == answer:
            print("Correct!\n")
            scores[current_player] += 1
        else:
            print(f"Wrong! The correct answer is {answer}.\n")

    print("Final scores:")
    print(f"{player1}: {scores[0]}")
    print(f"{player2}: {scores[1]}")

    if scores[0] > scores[1]:
        print(f"{player1} wins!")
    elif scores[1] > scores[0]:
        print(f"{player2} wins!")
    else:
        print("It's a tie!")