from abc import ABC, abstractmethod


class StrategyLevels(ABC):

    @abstractmethod
    def max_attempts(self):
        pass

    @abstractmethod
    def lenght_words(self):
        pass

    @abstractmethod
    def level_name(self):
        pass


class EasyLevel(StrategyLevels):
    def max_attempts(self):
        return 8

    def lenght_words(self):
        return 5

    def level_name(self):
        return "Easy Level"

class HardLevel(StrategyLevels):
    def max_attempts(self):
        return 4

    def lenght_words(self):
        return 5

    def level_name(self):
        return "Hard Level"
    


    

        