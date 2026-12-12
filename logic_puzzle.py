from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)
    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("\nWhat is the original security code?")
    def check_answer(self, user_answer):
        if self.get_status():
            return False
        if self.is_locked_out():
            return False
        try:
            answer = int(user_answer.strip())
        except ValueError:
            return False
        if self.is_correct(answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False