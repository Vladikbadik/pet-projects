from abc import ABC, abstractmethod
import random
from dictionary import Dictionary
from strategylevels import StrategyLevels

class WordGame(ABC):
    def __init__(self,dictionary: Dictionary, strategy: StrategyLevels):
        self.dictionary = dictionary
        self.strategy = strategy

        self.max_attempts = strategy.max_attempts()
        self.lenght_words = strategy.lenght_words()
        self.main_word = ""
        self.is_running = False
        self.current_attempts = 0

    def launching_game(self):
        self.is_running = True
        self.current_attempts = 0
        words = [word for word in self.dictionary.word_list() if len(word) == self.lenght_words]
        self.main_word = random.choice(words)
    
    @abstractmethod
    def make_attempt(self, word: str):
        pass

    @abstractmethod
    def game_status(self):
        pass
