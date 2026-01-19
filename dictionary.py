import random
from typing import List
class Dictionary:
    
 def  __init__(self):
          self.words: List[str] = []

          file = open("words.txt")

          text: str = file.read()
          
          file.close()

          self.words: List[str] = text.split()
    
 def validation(self,word: str):
          if word in self.words:
               return True
          return False
 def add_new_word(self, new_word: str):
       if new_word not in self.words:
             self.words.append(new_word)
 def get_words_number(self) -> int:
       return len(self.words)

 def word_list(self) -> List[str]:
     return self.words
 
     
