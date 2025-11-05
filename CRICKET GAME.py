import random

def play_delivery():
    # Simulate the bowler's delivery
    delivery_outcomes = ["dot ball", "single", "double", "triple", "four", "six", "wicket"]
    delivery_result = random.choice(delivery_outcomes)
    return delivery_result

def cricket_game():
    runs = 0
    wickets = 0
    balls = 0

    print("Welcome to Text-based Cricket Game!")
    print("You are the batsman. Try to score as many runs as possible.")

    while True:
        input("Press Enter to face the next delivery...")
        balls += 1
        delivery = play_delivery()

        if delivery == "wicket":
            wickets += 1
            print("You're out! You scored", runs, "runs with", wickets, "wickets down in", balls, "balls.")
            break
        else:
            if delivery == "dot ball":
                print("Dot ball!")
            else:
                runs += (delivery == "four") * 4 + (delivery == "six") * 6 + (delivery != "dot ball") * 1
                print("You scored", runs, "runs on this delivery.")

            print("Current score:", runs, "runs with", wickets, "wickets down in", balls, "balls.")

if __name__ == "__main__":
    cricket_game()
