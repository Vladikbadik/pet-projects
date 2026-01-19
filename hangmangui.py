import tkinter as tk
from typing import Optional
from tkinter import messagebox
from hangman import Hangman
from strategylevels import EasyLevel

class HangmanGUI:
    def __init__(self, window, dictionary, menu_callback, session: Optional[object]):
        self.window = window
        self.dictionary = dictionary
        self.go_back = menu_callback 
        self.session = session 

        self.game = Hangman(self.dictionary, EasyLevel())
        self.game.launching_game()

        self.draw_screen()

    def draw_screen(self) -> None:
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Button(self.window, text="Back to Menu", command=self.go_back).pack(pady=10)

        tk.Label(self.window, text="HANGMAN GAME").pack(pady=10)
        word_text = " ".join(self.game.display_word) 
        word_text = word_text.upper() 
        
        self.label_word = tk.Label(self.window, text=word_text)
        self.label_word.pack(pady=20)

        mistakes_text = f"Mistakes: {self.game.current_attempts} from {self.game.max_attempts}"
        self.label_stats = tk.Label(self.window, text=mistakes_text)
        self.label_stats.pack(pady=5)

        frame = tk.Frame(self.window)
        frame.pack(pady=10)

        tk.Label(frame, text="Enter letter:").pack(side="left", padx=5)
        
        self.entry = tk.Entry(frame, width=5)
        self.entry.pack(side="left", padx=5)
        
        tk.Button(frame, text="Guess", command=self.check_letter).pack(side="left", padx=5)

    
        used_text = f"Used letters: {self.game.guessed_letters}"
        self.label_used = tk.Label(self.window, text=used_text)
        self.label_used.pack(pady=20)

    def check_letter(self) -> None:
        letter = self.entry.get()
        self.entry.delete(0, tk.END)

        if len(letter) != 1:
            messagebox.showwarning("Enter exactly 1 letter!")
            return

        is_game_over, is_win = self.game.make_attempt(letter)

        self.draw_screen()
        if is_game_over:
            self.session.result_of_game(is_win, self.game.current_attempts)

            word = self.game.main_word.upper()
            
            if is_win:
                messagebox.showinfo("Win", f"You won! Word: {word}")
            else:
                messagebox.showinfo("Lost", f"You lost! Word: {word}")
            
            self.go_back()