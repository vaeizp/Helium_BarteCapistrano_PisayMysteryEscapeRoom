from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)
    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?")
    def check_answer(self, user_answer):
        if self.get_status():
                    print("You have already solved this puzzle.")
                    return False
        if self.is_locked_out():
            return False
        answer = int(user_answer.strip())
        if self.is_correct(answer):
                    self.mark_solved()
                    print("Correct!")
                    return True
        else:
            return False
            self.__attempts += 1