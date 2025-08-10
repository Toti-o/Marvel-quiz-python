# marvel_quiz.py

def marvel_quiz():
    questions = [
        {
            "question": "What is the real name of Iron Man?",
            "options": ["A) Tony Stark", "B) Steve Rogers", "C) Bruce Banner", "D) Peter Parker"],
            "answer": "A"
        },
        {
            "question": "Which Infinity Stone does Vision have?",
            "options": ["A) Time Stone", "B) Mind Stone", "C) Reality Stone", "D) Power Stone"],
            "answer": "B"
        },
        {
            "question": "Who is the king of Wakanda?",
            "options": ["A) T'Challa", "B) M'Baku", "C) Killmonger", "D) Okoye"],
            "answer": "A"
        },
        {
            "question": "What is Thor’s hammer called?",
            "options": ["A) Stormbreaker", "B) Mjolnir", "C) Gungnir", "D) Asgardian Axe"],
            "answer": "B"
        },
        {
            "question": "Who was the villain in Avengers: Endgame?",
            "options": ["A) Ultron", "B) Loki", "C) Thanos", "D) Red Skull"],
            "answer": "C"
        }
    ]

    score = 0

    for q in questions:
        print("\n" + q["question"])
        for opt in q["options"]:
            print(opt)

        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was {q['answer']}.")

    print(f"\nYour final score: {score}/{len(questions)}")

while True:
    marvel_quiz()
    play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing! 🦸‍♂️")
        break
