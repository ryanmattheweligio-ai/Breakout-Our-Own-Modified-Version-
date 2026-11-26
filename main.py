"""Convenience entry point so the game can still be launched with ``python main.py``.

The game itself lives in the ``breakout`` package; see ``breakout/game.py``.
"""

from breakout.game import main

if __name__ == "__main__":
    main()
