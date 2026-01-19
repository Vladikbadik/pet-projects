import tkinter as tk
from typing import Optional, List, Callable
from dictionary import Dictionary
from gamesession import GameSession
from wordlegui import WordleGUI
from hangmangui import HangmanGUI

class GameApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Game Collection")
        self.window.geometry("600x700")

        self.dictionary = Dictionary()
        
        self.history: List = [] 

        self.show_main_menu()

    def clear_window(self) -> None:
        
        for widget in self.window.winfo_children():
            widget.destroy()

    def show_main_menu(self) -> None:
        self.clear_window()

        
        tk.Label(self.window, text="MAIN MENU").pack(pady=30)
    
        total_score = GameSession.total_score(self.history)
        wins_count = len(GameSession.won_sessions(self.history))
        total_games = len(self.history)

        
        stats_frame = tk.Frame(self.window, borderwidth=1)
        stats_frame.pack(pady=10, padx=20, ipadx=10, ipady=10)
        
        tk.Label(stats_frame, text="Your Statistics:").pack()
        tk.Label(stats_frame, text=f"Total Score: {total_score}").pack()
        tk.Label(stats_frame, text=f"Wins: {wins_count} / {total_games}").pack()
        

        tk.Button(self.window, text="Play WORDLE", width=20, height=2,
                  command=self.start_wordle).pack(pady=10)

        tk.Button(self.window, text="Play HANGMAN", width=20, height=2,
                  command=self.start_hangman).pack(pady=10)

        tk.Button(self.window, text="Exit", command=self.window.quit, fg="red").pack(pady=30)

    def start_wordle(self) -> None:
        self.clear_window()
        new_session = GameSession("Wordle", "Easy")
        self.history.append(new_session)
        WordleGUI(self.window, self.dictionary, self.show_main_menu, new_session)

    def start_hangman(self) -> None:
        self.clear_window()
        new_session = GameSession("Hangman", "Easy")
        self.history.append(new_session)
        HangmanGUI(self.window, self.dictionary, self.show_main_menu, new_session)

    
