from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


# Step 8: Create the puzzle objects
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()


escape_puzzles = [cipher_terminal, logic_console, final_vault]

# step 9 
def run_puzzle(puzzle):

    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    result = puzzle.check_answer(user_answer)

    if result:
        print("Correct! Puzzle solved.")
    else:
        print("Incorrect answer.")

        print("Attempts:", puzzle.get_attempts())
        print(f"Remaining: {max(0, 3 - puzzle.get_attempts())}")

        if puzzle.is_locked_out():
            print("SECURITY LOCKED!")
    return result

# step 10 
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status() and not puzzle.is_locked_out():
            return puzzle
    return None

# step 11 
def view_progress():
    print("\n===== PUZZLE PROGRESS =====")
    current_puzzle = get_current_puzzle()
    for i, puzzle in enumerate(escape_puzzles):
        if puzzle.get_status():
            status = "SOLVED"

        elif puzzle.is_locked_out():
            status = "SECURITY LOCKED"

        elif puzzle == current_puzzle:
            status = "AVAILABLE"

        else:
            status = "LOCKED"

        print(str(i + 1) + ". " + puzzle.get_puzzle_name() + " - " + status)

# Step 12: Show incorrect attempts
def view_attempts():
    print("\n===== INCORRECT ATTEMPTS =====")
    total = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(puzzle.get_puzzle_name() + ": " + str(attempts))

        total += attempts

    print("-----------------------------")
    print("Total Incorrect Attempts:", total)

# Step 13: Solve the current puzzle
def solve_current_puzzle():
    puzzle = get_current_puzzle()
    if puzzle is None:

        if all(p.is_locked_out() or p.get_status() for p in escape_puzzles):
            if all(p.get_status() for p in escape_puzzles):
                print("\n=====ESCAPE SUCCESSFUL! =====")
                print("You have unlocked the laboratory !")
            else:
                print("No more puzzles are available .")
        return

    result = run_puzzle(puzzle)

    if result:
        if get_current_puzzle() is not None:
            print("The next puzzle is not available .")

        else:
            print("\n=====ESCAPE SUCCESSFUL ! =====")
            print("You have unlocked the laboratory !")

    else:
        print("Return to menu.")