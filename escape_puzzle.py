from abc import ABC, abstractmethod


class EscapePuzzle:
    def __init__(puzzle_name, answer, solved, attempts):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = solved
        self.__attempts = attempts
    def get_status(solved):
        return solved
    def get_attempts(attempts):
        return attempts
    