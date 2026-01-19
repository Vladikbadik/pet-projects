
from typing import Optional
import random
from strategylevels import StrategyLevels, EasyLevel, HardLevel
from wordgame import WordGame
from dictionary import Dictionary


class Hangman(WordGame):

    def __init__(self, dictionary: Optional[Dictionary] = None, strategy: Optional[StrategyLevels] = None):
        dictionary = dictionary or Dictionary()
        strategy = strategy or EasyLevel()
        super().__init__(dictionary, strategy)

        self.guessed_letters = []
        self.display_word = []

    def launching_game(self, secret: Optional[str] = None):
      
        if secret:
            self.main_word = secret.lower()
            self.is_running = True
        else:
            super().launching_game()  
        self.display_word = ['_' if ch.isalpha() else ch for ch in self.main_word]
        self.guessed_letters = []
        return self.main_word

    def make_attempt(self, guess: str):
        if not self.is_running:
            raise Exception("Game is not running. Call launching_game() first.")

        if not guess:
            return False, False

        guess = guess.lower()

        
        if len(guess) != 1:
            print("Enter a one letter!")
            return False, False

        if guess in self.guessed_letters:
            print("This letter is already used")
            return False, False
        
        self.guessed_letters.append(guess)

        guess = guess.lower()        

        game_over = False
        is_won = False

        if guess in self.main_word:
            for i, letter in enumerate(self.main_word):
                if letter == guess:
                    self.display_word[i] = guess
            if '_' not in self.display_word:
                game_over = True
                is_won = True
        else:
            self.current_attempts += 1
            if self.current_attempts >= self.max_attempts:
                game_over = True

        if game_over:
            self.is_running = False

        return game_over, is_won

    def game_status(self):
        print(f"Word: {self.display_word}")
        print(f"Mistakes: {self.current_attempts}/{self.max_attempts}")
        print(f"Used letters: {', '.join(self.guessed_letters)}")



if __name__ == "__main__":
    hng = Hangman()             
    hng.launching_game()      
    print(f"Secret (test): {hng.main_word}")
    hng.make_attempt("")
    hng.game_status()
