import random

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "2. Who developed Python?",
        "options": ["A. James Gosling", "B. Dennis Ritchie", "C. Guido van Rossum", "D. Elon Musk"],
        "answer": "C"
    },
    {
        "question": "3. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. define", "D. fun"],
        "answer": "B"
    },
    {
        "question": "4. Which planet is called the Red Planet?",
        "options": ["A. Earth", "B. Venus", "C. Mars", "D. Jupiter"],
        "answer": "C"
    },
    {
        "question": "5. What is the output of 10 + 20?",
        "options": ["A. 10", "B. 20", "C. 30", "D. 40"],
        "answer": "C"
    }
]

random.shuffle(questions)

score = 0

print("=" * 50)
print("        WELCOME TO PYTHON QUIZ")
print("=" * 50)

name = input("Enter your name: ")
print(f"\nWelcome {name}! Best of Luck.\n")

for i, q in enumerate(questions, start=1):
    print(f"Question {i}")
    print(q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").upper()

    if answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer is {q['answer']}\n")

print("=" * 50)
print("             QUIZ COMPLETED")
print("=" * 50)

print(f"Name       : {name}")
print(f"Score      : {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage : {percentage:.2f}%")

if percentage >= 80:
    print("Grade      : A+ 🎉")
elif percentage >= 60:
    print("Grade      : A")
elif percentage >= 40:
    print("Grade      : B")
else:
    print("Grade      : Fail 😢")

print("\nThank you for playing!")
