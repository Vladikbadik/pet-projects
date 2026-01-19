from wordgame import WordGame
from dictionary import Dictionary
from strategylevels import StrategyLevels, EasyLevel, HardLevel
class Wordle(WordGame):
    def __init__(self, dictionary: Dictionary, strategy: StrategyLevels):
        strategy = strategy or EasyLevel()
        super().__init__(dictionary, strategy)
        self.guessed_words = []


    def launching_game(self):
        super().launching_game()

    def make_attempt(self, guess: str):
        if not self.is_running:
            raise Exception("Game is not running. Please launch the game first.")
        
        if len(guess) != self.lenght_words:
            raise ValueError(f"Guess must be {self.lenght_words} letters long.")
        
        if not self.dictionary.validation(guess):
            raise ValueError("The guessed word is not in the dictionary.")
        
        self.current_attempts += 1
        self.guessed_words.append(guess)

        if guess == self.main_word:
            self.is_running = False
            return True  
        
        if self.current_attempts >= self.max_attempts:
            self.is_running = False
        
        return False  
    
    def game_status(self):
        print(f" Attempts used: {self.current_attempts}/{self.max_attempts}")

        if self.guessed_words:
            last_guess = self.guessed_words[-1]
            feedback =[]

            for i, letter in enumerate(last_guess):
                if letter == self.main_word[i]:
                    feedback.append(f"{letter} - Correct position")
                elif letter in self.main_word:
                    feedback.append(f"{letter} - In wrong position")
                else:
                    feedback.append(f"{letter} - Not in the word")
                print(f"Result is : {feedback}")




    

    