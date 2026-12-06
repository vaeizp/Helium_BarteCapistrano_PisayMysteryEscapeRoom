from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Puzzle", "PISAY")
    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message: \nQJTBZ")
        print("\n**Hint**: Move each letter one letter backward in the alphabet.")
    def check_answer(self, user_answer):
        if self.get_status():
            print("You have already solved this puzzle.")
            return False
        if self.is_locked_out():
            return False
        answer = user_answer.strip().upper()
        if self.is_correct(answer):
            self.mark_solved()
            print("Correct!")
            return True
        else:
            return False
