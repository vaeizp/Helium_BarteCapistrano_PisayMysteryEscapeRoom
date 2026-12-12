from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):

    def __init__(self):
       super().__init__("Final Security Lock ", "5152")

    def display_puzzle(self):
        print("\n===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print()
        print("1. Number of letters in the decoded")
        print("   message from Puzzle 1.")
        print()
        print("2. Original Security code from puzzle 2.")
        print()
        print("3.Number of puzzles before this vault.")
        print()
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            print("This puzzle is already completed or locked.")
            return False
        answer = "".join(user_answer.split())

        if len(answer) != 4 or not answer.isdigit():
            self.record_attempt()
            print("Invalid Input. Enter exactly four digits.")
            return False

        if self.is_correct(answer):
            self.mark_solved()
            print("Correct! Final Security Lock unlocked!")
            return True

        else:
            self.record_attempt()
            print("Incorrect code. Try again.")
            return False
        