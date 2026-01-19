import tkinter as tk
from tkinter import messagebox
from pyswip import Prolog
from typing import Optional, List
from dictionary import Dictionary
from wordle import Wordle
from strategylevels import EasyLevel

class WordleGUI:
    def __init__(self, window, dictionary, menu_callback, session: Optional[object]):
        self.window = window
        self.dictionary = dictionary
        self.go_back = menu_callback
        self.session = session 

        self.prolog = Prolog()
        try:
            self.prolog.consult("rules.pl")
        except:
            messagebox.showerror( "Cannot find rules.pl file")

        self.game = Wordle(self.dictionary, EasyLevel())
        self.game.launching_game()
        
        self.current_row: int = 0
        self.cells = [] 

        self.draw_screen()

    def draw_screen(self) -> None:
        
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Button(self.window, text="Back to Menu", command=self.go_back).pack(pady=10)
        
        tk.Label(self.window, text="WORDLE GAME").pack(pady=10)

        self.entry = tk.Entry(self.window)
        self.entry.pack(pady=5)

        tk.Button(self.window, text="Check Word", command=self.check_word).pack(pady=5)

        
        frame = tk.Frame(self.window)
        frame.pack(pady=10)

        for r in range(6):
            row_list = []
            for c in range(5):
        
                lbl = tk.Label(frame, text="?", width=4, height=2)
                lbl.grid(row=r, column=c, padx=2, pady=2)
                row_list.append(lbl)
            self.cells.append(row_list)

    def check_word(self) -> None:
        guess = self.entry.get().lower()

        
        if len(guess) != 5:
            messagebox.showwarning("Error", "Need 5 letters!")
            return
        if not self.dictionary.validation(guess):
            messagebox.showwarning("Error", "Word not in dictionary!")
            return

        target = self.game.main_word
        target_list = list(target) 
        guess_list = list(guess)   
        
        query = f"check_word({target_list}, {guess_list}, Colors)"
        
        try:
            result = list(self.prolog.query(query))
            
            if result:
                colors = result[0]['Colors']
                current_labels = self.cells[self.current_row]
                
                for i in range(5):
                    color_name = str(colors[i])
                    
                    bg = "gray"
                    if color_name == "green": bg = "green"
                    elif color_name == "yellow": bg = "orange"
                    
                    current_labels[i].config(text=guess[i].upper(), bg=bg)
            else:
                messagebox.showerror("Error", "Prolog error")
                return
                
        except Exception as e:
            messagebox.showerror("Error", f"Prolog crash: {e}")
            return
        is_win = self.game.make_attempt(guess)

        if is_win:
            self.session.result_of_game(True, self.current_row + 1)
            
            messagebox.showinfo("Win", f"You won! Word: {target}")
            self.go_back()

        elif not self.game.is_running:
            self.session.result_of_game(False, 6)
            
            messagebox.showinfo("Lose", f"Game over! Word: {target}")
            self.go_back()
        else:
            self.current_row += 1
            self.entry.delete(0, "end")