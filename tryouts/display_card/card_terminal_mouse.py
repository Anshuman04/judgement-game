"""
Terminal-based clickable cards using textual library
Install with: pip install textual
"""

from textual.app import App, ComposeResult
from textual.widgets import Static, Container
from textual.containers import Horizontal
from textual import events

suites = {"h": "♥", "d": "♦", "c": "♣", "s": "♠"}

class ClickableCard(Static):
    def __init__(self, rank: str, suite: str, **kwargs):
        self.rank = rank
        self.suite = suite
        super().__init__(self._render_card(), **kwargs)
    
    def _render_card(self) -> str:
        lines = [
            "┌──────────┐",
            f"│{self.rank:<10}│",
            "│          │",
            f"│{suites[self.suite]:^10}│",
            "│          │",
            f"│{self.rank:>10}│",
            "└──────────┘"
        ]
        return "\n".join(lines)
    
    def on_click(self, event: events.Click) -> None:
        self.notify(f"Clicked: {self.rank} of {suites[self.suite]}")

class CardApp(App):
    CSS = """
    ClickableCard {
        margin: 1;
        padding: 1;
        border: solid white;
        background: white;
        color: black;
    }
    
    ClickableCard:hover {
        background: lightblue;
    }
    
    Container {
        background: green;
    }
    """
    
    def compose(self) -> ComposeResult:
        hand = [("10", "h"), ("10", "c"), ("A", "s"), ("4", "d")]
        
        with Container():
            with Horizontal():
                for rank, suite in hand:
                    yield ClickableCard(rank, suite)

if __name__ == "__main__":
    app = CardApp()
    app.run() 