"""Mystery Mansion - a 3D observation and deduction game.

Run with:  python main.py
"""
from ursina import Ursina, window, Color

from game import config
from game.game_manager import Game

app = Ursina(title=config.TITLE, borderless=False, fullscreen=False, vsync=True, development_mode=False)
window.color = Color(0.04, 0.05, 0.09, 1)
window.exit_button.visible = False
window.fps_counter.enabled = False

game = Game()

if __name__ == "__main__":
    app.run()
