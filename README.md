# 🎮 BREAKOUT - Python Game

## ℹ️ About

**BREAKOUT** is a neon-styled 2D arcade game built in Python with Pygame. Control a
paddle to keep the ball in play, smash every block to clear the stage, and chase a
high score across **18 hand-designed levels**. It leans into an arcade **neon-glow**
look — a glowing ball with a comet trail, animated power-up badges, particle bursts
and screen shake on every impact, and polished HUD timers — all drawn procedurally
in code (no external art packs).

### 🎮 Gameplay Features

- **Mouse-controlled paddle** with a soft neon glow.
- **Five power-ups**, each a distinct animated badge that falls to be caught:
  - 🟩 **Grow** — widens the paddle
  - 🟦 **Magnet** — the ball sticks to the paddle so you can aim your release
  - 🟥 **Fire** — the paddle shoots upward (left-click to fire)
  - 🔵 **Multi-ball** — spawns extra balls
  - 🟨 **Fire-ball** — balls burn straight through blocks
- **18 varied levels** with coloured blocks, two-hit **bricks**, and animated **lava**.
- **Juicy feedback** — ball trail, impact sparks, flashes and screen shake.
- Live **score** with a pop animation and on-screen **power-up timers**.

Levels are plain-text grids under [`assets/levels/`](assets/levels/) — see
[`assets/levels/readme.txt`](assets/levels/readme.txt) for the format, so you can
tweak them or add your own.

## 🖥️ Setup

Follow these steps to set up the project on your machine:

### ✅ Prerequisites

- Python 3.9+ installed on your system.
- Git installed (if you want to clone the repository).

> The game uses [`pygame-ce`](https://pyga.me/) (the community edition of pygame,
> a drop-in replacement) so that prebuilt wheels are available on current Python
> versions, including Python 3.14.

### 🖥️ Installation

1. Clone the GitHub repository to your local machine:

   ```
   git clone https://github.com/daniyalaamir110/BREAKOUT.git
   ```

2. Navigate to the project directory:

   ```
   cd BREAKOUT
   ```

3. Create a virtual environment:

   #### Windows

   ```bash
   python -m venv venv
   ```

   #### Linux/macOS

   ```bash
   python3 -m venv venv
   ```

4. Activate the virtual environment:

   #### Windows

   ```bash
   venv\Scripts\activate
   ```

   #### Linux/macOS

   ```bash
   source venv/bin/activate
   ```

5. Install the required packages from `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

### 😃 Run the Game

Now that you have set up the project and activated the virtual environment, you can run the game either way:

```bash
python main.py
```

```bash
python -m breakout
```

## 🗂️ Project Structure

The game is organized as a `breakout` package:

```
breakout/
├── config.py      # constants: colours, dimensions, speeds, scoring
├── resources.py   # image loading (Resources.load)
├── effects.py     # explosions, title animation, level text
├── entities.py    # Ball, Paddle, Wall, Fire
├── powerups.py    # the five catchable power-ups
├── blocks.py      # Block, Brick, Lava targets
└── game.py        # the Game class, state machine and main loop
```

`main.py` is a thin entry point into `breakout.game:main`. All shared state
(sprite groups, paddle, balls, score, level) lives on the `Game` object rather
than in module globals.

## 🎮 Controls

- Move the paddle: Move your mouse horizontally.
- Shoot (with power-up): Left-click.

## ℹ️ Gameplay Instructions

- Keep the ball from falling off the screen by bouncing it with the paddle.
- Break all the blocks to advance to the next level.
- Collect power-ups to gain advantages like shooting abilities.
- Aim for the highest score possible!

## 📸 Screenshots

### Title screen

![Title screen](screenshots/splash.png)

### Gameplay

Neon ball with a comet trail, falling power-up badges, impact sparks, and the
power-up timers along the bottom.

![Gameplay](screenshots/gameplay.png)

### A level in play

One of the 18 stages (the spiral), with the level banner sweeping in.

![Spiral level](screenshots/level_spiral.png)

## 🥇 Credits

- This game was created by [Daniyal Aamir (daniyalaamir110)](https://github.com/daniyalaamir110).

Enjoy playing **BREAKOUT**! Don't forget to give a ⭐
