from dice import dice
from exit import exit

print("*_*_* WELCOME TO THE GAME OF LUCK *_*_*")
print("*_*_* TWO PLAYERS ARE REQUIRED TO PLAY THIS GAME *_*_*\n")

while True:
    print("Enter your choice : ")
    print("GO ---> [1]")
    print("EXIT ---> [2]\n")

    response = int(input("\nYour Choice : "))

    if response == 1:
        person1 = input("Enter the name of Player 1 : ")
        person2 = input("Enter the name of Player 2 : ")

        p1 = 0
        p2 = 0

        rounds = 3

        for i in range(rounds):
            print(f"\n--- Round {i+1} ---")

            print(f"{person1}, press enter to roll")
            input()
            p1 += dice()

            print(f"{person2}, press enter to roll")
            input()
            p2 += dice()


            print(f"\n--- Score After {i+1} Round ---")
            print(f"{person1} : {p1}")
            print(f"{person2} : {p2}")

        print("\n----- FINAL RESULTS -----")
        print(f"{person1}'s score : {p1}")
        print(f"{person2}'s score : {p2}")

        if p1 > p2:
            print(f"{person1} is the winner. \n")
        elif p2 > p1:
            print(f"{person2} is the winner. \n")
        else:
            print("It's a tie. \n")

    elif response == 2:
        exit()
        break

    else:
        print("Invalid choice. Try again.\n")