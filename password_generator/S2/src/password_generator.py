from abc import ABC, abstractmethod
from random import choice


class PasswordGenerator:
    

    def generate(self , length):
        self.length = length


class PinPasswordGenerator(PasswordGenerator):
    @abstractmethod


    def __init__(self):
        self.digits = '0123456789'                                      

    def generate(self, length):
        self.length = length
        return ''.join(choice(self.digits) for _ in range(self.length))
    

class RandomPasswordGenerator(PasswordGenerator):
    @abstractmethod

    def __init__(self):
        self.character = "abcdefg"
        self.digits = '0123456789'  
        self.symbol = "@#!$" 

    def generate(self , length:int , havennumbers:bool , havesymbol:bool):
        self.availablechar = self.character
        self.length = length

        if havennumbers :
            self.availablechar += self.digits
        if havesymbol :
            self.availablechar += self.symbol

        return ''.join(choice(self.availablechar) for _ in range (self.length))
    

class MemoriblePasswordGenerator(PasswordGenerator):
    @abstractmethod


    def __init__(self):
        self.paramslist = ["ali" , "apple" , "book" , "orange" , "tree" , "bag"]
    

    def generate(self, length , separator:chr):
        self.length = length
        self.separator = separator
        return self.separator.join(choice(self.paramslist) for _ in range (self.length))
     
 
        
