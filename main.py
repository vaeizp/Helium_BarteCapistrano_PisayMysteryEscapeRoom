from game_system import (view_progress, solve_current_puzzle, view_attempts)


def main():
    while True:


        print("\n================================")
        print(" PISAY MYSTERY ESCAPE ROOM")
        print("================================")
        print("1. View Puzzle progress")
        print("2. Solve current puzzle")
        print("3. View incorrect attempts")
        print("4. Exit Game")
        print("================================")


        choice = input("Enter your choice: ")


        if choice == "1":
            view_progress()

        elif choice == "2":
            solve_current_puzzle()

        elif choice == "3":
            view_attempts()

        elif choice == "4":
            print("Thank you for playing!")
            
            break

        else:
            print("Invalid choice! Try again.")
        if __name__ == "__main__":
            main()



main()