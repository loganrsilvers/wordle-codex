"""Console Wordle game driven by a finite state machine (FSM).

Run:
    python3 wordle_fsm.py
"""

from __future__ import annotations

from enum import Enum, auto


class RoundState(Enum):
    WORD_ENTRY = auto()
    CONFIRM = auto()
    SCORE = auto()
    IS_WINNER = auto()
    REVIEW = auto()
    CONFIRM_AFTER_REVIEW = auto()
    DISPLAY = auto()


class Wordle:
    MAX_ATTEMPTS = 6

    def __init__(self, secret_word: str) -> None:
        cleaned_word = secret_word.strip().lower()
        if len(cleaned_word) != 5 or not cleaned_word.isalpha():
            raise ValueError("secret_word must be exactly 5 letters")

        self.secret_word = cleaned_word
        self.attempt_count = 0
        self.has_won = False
        self.attempts: list[str] = []

    def Score(self, guess: str) -> None:
        """Record an attempt and update attempt count."""
        self.attempts.append(guess)
        self.attempt_count += 1

    def IsWinner(self, guess: str) -> bool:
        """Set has_won to True when guess exactly matches secret word."""
        self.has_won = guess == self.secret_word
        return self.has_won

    def _get_valid_guess(self) -> str:
        while True:
            guess = input("Enter a 5-letter guess: ").strip().lower()
            if len(guess) == 5 and guess.isalpha():
                return guess
            print("Invalid input. Please enter exactly five letters.")

    def _confirm_guess(self, guess: str, prompt: str = "Proceed with this guess? (y/n): ") -> bool:
        while True:
            response = input(prompt).strip().lower()
            if response in {"y", "yes"}:
                return True
            if response in {"n", "no"}:
                return False
            print("Please type y/yes or n/no.")

    def _review_last_attempt(self) -> None:
        guess = self.attempts[-1]
        present_letters = sorted(set(letter for letter in guess if letter in self.secret_word))
        correct_position_letters = [
            letter for idx, letter in enumerate(guess) if letter == self.secret_word[idx]
        ]

        print("\nReview")
        print(f"Letters present in secret word: {' '.join(present_letters) if present_letters else 'None'}")
        print(
            "Letters in correct position: "
            f"{' '.join(correct_position_letters) if correct_position_letters else 'None'}"
        )

    def Display(self) -> None:
        print("\n=== Round Summary ===")
        if self.attempts:
            print("Attempts:")
            for idx, attempt in enumerate(self.attempts, start=1):
                print(f"  {idx}. {attempt}")
        else:
            print("Attempts: None")

        print(f"Attempt count: {self.attempt_count}")
        print("You Won." if self.has_won else "You Lost.")
        input("Press Enter to return to the main menu...")

    def PlayRound(self) -> None:
        state = RoundState.WORD_ENTRY
        pending_guess = ""

        while True:
            if state == RoundState.WORD_ENTRY:
                pending_guess = self._get_valid_guess()
                state = RoundState.CONFIRM

            elif state == RoundState.CONFIRM:
                print(f"You entered: {pending_guess}")
                if self._confirm_guess(pending_guess):
                    state = RoundState.SCORE
                else:
                    state = RoundState.WORD_ENTRY

            elif state == RoundState.SCORE:
                self.Score(pending_guess)
                state = RoundState.IS_WINNER

            elif state == RoundState.IS_WINNER:
                if self.IsWinner(pending_guess):
                    state = RoundState.DISPLAY
                elif self.attempt_count >= self.MAX_ATTEMPTS:
                    state = RoundState.DISPLAY
                else:
                    state = RoundState.REVIEW

            elif state == RoundState.REVIEW:
                self._review_last_attempt()
                state = RoundState.CONFIRM_AFTER_REVIEW

            elif state == RoundState.CONFIRM_AFTER_REVIEW:
                print("Moving to next guess...")
                state = RoundState.WORD_ENTRY

            elif state == RoundState.DISPLAY:
                self.Display()
                return


def main() -> None:
    while True:
        print("\n=== Wordle Menu ===")
        print("1. Play a round of Wordle")
        print("2. Leave")
        choice = input("Choose an option (1/2): ").strip()

        if choice == "1":
            game = Wordle(secret_word="apple")
            game.PlayRound()
        elif choice == "2":
            print("Thanks for Playing and come back another time!")
            break
        else:
            print("Invalid choice. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
