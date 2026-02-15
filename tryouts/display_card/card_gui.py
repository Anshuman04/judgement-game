import tkinter as tk
from tkinter import messagebox

suites = {
    "h": "♥",
    "d": "♦",
    "c": "♣",
    "s": "♠"
}

ranks = {
    "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", 
    "9": "9", "10": "10", "j": "J", "q": "Q", "k": "K", "a": "A"
}

class ClickableCard:
    def __init__(self, parent, rank, suite, x, y):
        self.rank = rank
        self.suite = suite
        
        # Create frame for the card
        self.frame = tk.Frame(parent, relief="raised", borderwidth=2, bg="white")
        self.frame.place(x=x, y=y, width=100, height=140)
        
        # Top rank
        tk.Label(self.frame, text=rank, font=("Arial", 12), bg="white").place(x=5, y=5)
        
        # Center suite symbol
        color = "red" if suite in ["h", "d"] else "black"
        tk.Label(self.frame, text=suites[suite], font=("Arial", 24), 
                fg=color, bg="white").place(x=35, y=50)
        
        # Bottom rank (rotated)
        tk.Label(self.frame, text=rank, font=("Arial", 12), bg="white").place(x=75, y=115)
        
        # Make the entire card clickable
        self.frame.bind("<Button-1>", self.on_click)
        for child in self.frame.winfo_children():
            child.bind("<Button-1>", self.on_click)
    
    def on_click(self, event):
        messagebox.showinfo("Card Clicked", f"You clicked: {self.rank} of {suites[self.suite]}")

class CardGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Clickable Cards")
        self.root.geometry("600x200")
        self.root.configure(bg="green")
        
        # Create some sample cards
        hand = [("10", "h"), ("10", "c"), ("A", "s"), ("4", "d")]
        
        for i, (rank, suite) in enumerate(hand):
            ClickableCard(self.root, rank, suite, i * 120 + 20, 30)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = CardGame()
    game.run() 