import random


questions = [
    ["How many days are there in a week?", "5", "6", "7", "8", 3],
    ["Which color is at the top in the Indian national flag?", "Green", "White", "Saffron", "Blue", 3],
    ["What is the capital of India?", "Mumbai", "New Delhi", "Kolkata", "Chennai", 2],
    ["Who wrote the Indian national anthem Jana Gana Mana?", "Rabindranath Tagore", "Bankim Chandra Chatterjee", "Sarojini Naidu", "Subhas Chandra Bose", 1],
    ["Which planet is known as the Red Planet?", "Venus", "Mars", "Jupiter", "Mercury", 2],
    ["In computers, what does CPU stand for?", "Central Process Unit", "Central Processing Unit", "Computer Processing Unit", "Control Processing Unit", 2],
    ["Which river is known as the holy river of Varanasi?", "Yamuna", "Narmada", "Ganga", "Godavari", 3],
    ["Who was the first Prime Minister of independent India?", "Sardar Patel", "Jawaharlal Nehru", "Rajendra Prasad", "Lal Bahadur Shastri", 2],
    ["Which gas is most abundant in Earth's atmosphere?", "Oxygen", "Hydrogen", "Nitrogen", "Carbon Dioxide", 3],
    ["The term GDP stands for?", "Gross Domestic Product", "General Development Product", "Gross Development Plan", "Global Domestic Production", 1],
    ["Which Mughal emperor built the Taj Mahal?", "Babur", "Akbar", "Shah Jahan", "Humayun", 3],
    ["Who discovered penicillin?", "Alexander Fleming", "Louis Pasteur", "Isaac Newton", "Albert Einstein", 1],
    ["Which Indian mathematician is associated with number theory and the Hardy-Ramanujan theorem?", "C. V. Raman", "Srinivasa Ramanujan", "Homi Bhabha", "S. N. Bose", 2],
    ["In economics, inflation means:", "Rise in general price levels", "Fall in production", "Increase in exports only", "Reduction in tax rates", 1],
    ["Which Indian mission successfully landed near the Moon's south pole in 2023?", "Chandrayaan-1", "Mangalyaan", "Chandrayaan-2", "Chandrayaan-3", 4],
]

# KBC-inspired money ladder (Question 1 to 15)
prize_ladder = [
    1000,
    2000,
    3000,
    5000,
    10000,
    20000,
    40000,
    80000,
    160000,
    320000,
    640000,
    1250000,
    2500000,
    5000000,
    10000000,
]

# Safe level floors: after Q5 and Q10, contestant keeps guaranteed amount.
safe_levels = {
    5: 10000,
    10: 320000,
}

current_winnings = 0
guaranteed_winnings = 0
used_lifelines = {
    "50-50": False,
    "audience": False,
    "phone": False,
}


def run_5050(current_question):
    correct_option = current_question[5]
    wrong_options = [1, 2, 3, 4]
    wrong_options.remove(correct_option)
    removed = random.sample(wrong_options, 2)
    remaining = sorted([opt for opt in [1, 2, 3, 4] if opt not in removed])

    print("50-50 Lifeline Used!")
    print("Remaining options:")
    for option in remaining:
        print(f"{option}. {current_question[option]}")


def run_audience_poll(current_question):
    correct_option = current_question[5]
    base_correct = random.randint(55, 75)
    remaining_votes = 100 - base_correct

    # Split remaining votes across three wrong options.
    split_1 = random.randint(5, remaining_votes - 10)
    split_2 = random.randint(3, remaining_votes - split_1 - 2)
    split_3 = remaining_votes - split_1 - split_2

    wrong_options = [1, 2, 3, 4]
    wrong_options.remove(correct_option)

    poll = {
        correct_option: base_correct,
        wrong_options[0]: split_1,
        wrong_options[1]: split_2,
        wrong_options[2]: split_3,
    }

    print("Audience Poll Lifeline Used!")
    print("Audience votes are:")
    for option in [1, 2, 3, 4]:
        print(f"Option {option}: {poll[option]}%")


def run_phone_a_friend(current_question):
    correct_option = current_question[5]
    print("Phone a Friend Lifeline Used!")
    print("Calling computer friend...")
    print(f"Computer friend says: I am sure the answer is Option {correct_option}.")


def show_lifeline_status():
    print("Available commands:")
    print("- Enter 1/2/3/4 to answer")
    print("- Enter 0 to Quit and take current winnings")
    if not used_lifelines["50-50"]:
        print("- Enter 50 for 50-50 lifeline")
    if not used_lifelines["audience"]:
        print("- Enter 77 for Audience Poll lifeline")
    if not used_lifelines["phone"]:
        print("- Enter 99 for Phone a Friend lifeline")

print("Welcome to Kaun Banega Crorepati - Python Edition!")
print("Answer each question by entering 1, 2, 3, or 4.")

for index, question in enumerate(questions, start=1):
    print("\n" + "=" * 60)
    print(f"Question {index} for ${prize_ladder[index - 1]:,}")
    print(question[0])
    print(f"1. {question[1]}")
    print(f"2. {question[2]}")
    print(f"3. {question[3]}")
    print(f"4. {question[4]}")
    show_lifeline_status()

    while True:
        try:
            answer = int(input("Your choice: "))

            if answer == 0:
                print(f"You chose to quit. You take home ${current_winnings:,}")
                quit()

            if answer == 50:
                if used_lifelines["50-50"]:
                    print("You already used 50-50 lifeline.")
                else:
                    used_lifelines["50-50"] = True
                    run_5050(question)
                continue

            if answer == 77:
                if used_lifelines["audience"]:
                    print("You already used Audience Poll lifeline.")
                else:
                    used_lifelines["audience"] = True
                    run_audience_poll(question)
                continue

            if answer == 99:
                if used_lifelines["phone"]:
                    print("You already used Phone a Friend lifeline.")
                else:
                    used_lifelines["phone"] = True
                    run_phone_a_friend(question)
                continue

            if answer in [1, 2, 3, 4]:
                break

            print("Please choose a valid command (1-4, 0, 50, 77, 99).")
        except ValueError:
            print("Invalid input. Please enter only numbers.")

    if question[5] == answer:
        current_winnings = prize_ladder[index - 1]
        print(f"Correct answer! You have won ${current_winnings:,}")

        if index in safe_levels:
            guaranteed_winnings = safe_levels[index]
            print(f"Safe level crossed! Your guaranteed amount is now ${guaranteed_winnings:,}")
    else:
        print(f"Wrong answer. The correct answer was option {question[5]}.")
        print(f"You take home the guaranteed amount: ${guaranteed_winnings:,}")
        break
else:
    print("\nOutstanding! You answered all questions correctly.")
    print(f"Final winnings: ${current_winnings:,}")