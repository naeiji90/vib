while True:
    choice = input("Do you want to play or exit? (play/exit): ").strip().lower()
    if choice in ("play", "exit"):
        break
    print("Please enter 'play' or 'exit'.\n")

if choice == "exit":
    print("Goodbye!")
else:
    questions = [
        ("Who is the best actor in the world?", ["Leonardo DiCaprio", "Denzel Washington", "Meryl Streep", "Tom Hanks"], "A"),
        ("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], "C"),
        ("How many continents are there?", ["5", "6", "7", "8"], "C")
    ]

    for question, options, answer in questions:
        print(question)
        for i, option in enumerate(options):
            print(f"{chr(65 + i)}. {option}")
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == answer:
            print("Correct!\n")
        else:
            print(f"Wrong! The correct answer is {answer}.\n")