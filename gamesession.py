from datetime import datetime

class GameSession:
    def __init__(self, game_name: str, difficulty: str):
        self.game_name = game_name
        self.difficulty = difficulty 
        self.attempts_used: int = 0
        self.is_won: bool = False
        self.start_game_time = datetime.now()
        self.end_game_time = datetime.now() 
    
    def result_of_game(self, status, attempts: int):
        self.is_won = status
        self.attempts_used = attempts
        self.end_game_time = datetime.now()

    def statistic_of_game(self) -> None:
        duration = self.end_game_time - self.start_game_time
        resultatik = "WIN!" if self.is_won else "LOSE!"
        print("---STATISTIC---")
        print(f"Game: {self.game_name} with {self.difficulty} mode")
        print(f"Attempts used: {self.attempts_used}")
        print(f"Reuslt {resultatik}")
        print("------------------------------------")
        print(f"Game duration: {duration}")

    def score(self) -> int:
        begin_score = 100
        return 0 if not self.is_won else (begin_score - self.attempts_used * 5)
    
    @staticmethod
    def scores(session: list):
        return list(map(lambda x: x.score(), session))
    
    @staticmethod
    def total_score(session: list):
        return sum(GameSession.scores(session))
    
    @staticmethod
    def won_sessions(session: list):
        return list(filter(lambda x: x.is_won, session))