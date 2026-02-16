# Guessing Game

A fun, interactive word guessing game built with Python. The player tries to guess a hidden word one letter at a time before running out of attempts — similar to classic Hangman.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## Table of Contents

- [About](#about)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [How to Play](#how-to-play)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## About

Guessing Game is a command-line word guessing game where a random word is selected from a built-in word bank, and the player must reveal it letter by letter within a limited number of attempts. It is a great project for beginners learning Python fundamentals such as loops, conditionals, string manipulation, and user input handling.

---

## Features

- **Random Word Selection** — A word is randomly chosen from a curated list of 12 words each round.
- **Interactive Gameplay** — The game greets the player by name and provides turn-by-turn feedback.
- **Visual Progress** — Correctly guessed letters are revealed in place; remaining letters are shown as underscores (`_`).
- **Input Validation** — Only single alphabetic characters are accepted; invalid input raises a clear error.
- **Turn Limit** — The number of allowed guesses equals the length of the hidden word, adding a layer of challenge.
- **No Dependencies** — Runs on the Python standard library alone. No installation of third-party packages required.

---

## Installation

### Prerequisites

- [Python 3.x](https://www.python.org/downloads/) installed on your system.

### Steps

1. **Clone the repository:**

   ```bash
   git clone https://github.com/NigarMajidzada/Guessing-Game.git
   ```

2. **Navigate to the project directory:**

   ```bash
   cd Guessing-Game
   ```

That's it — no additional dependencies to install.

---

## Usage

Run the game from your terminal:

```bash
python "Guessing Game.py"
```

Or, if your system uses `python3`:

```bash
python3 "Guessing Game.py"
```

### Sample Output

```
What is your name? Alice

Good Luck ! Alice

Guess the characters
_ _ _ _ _ _ _

guess a character: p
p _ _ _ _ _ _

guess a character: y
p y _ _ _ _ _

...
```

---

## How to Play

1. Launch the game in your terminal.
2. Enter your name when prompted.
3. A random word will be selected and displayed as a series of underscores.
4. Guess one letter at a time.
5. Each correct guess reveals all matching letters in the word.
6. Each incorrect guess costs you one attempt.
7. **Win** by guessing all the letters before your attempts run out.
8. **Lose** if you use all your attempts without completing the word.

> **Tip:** You have as many attempts as there are letters in the word, so choose wisely!

---

## Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository.
2. **Create** a new branch for your feature or fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make** your changes and test them.
4. **Commit** with a clear message:
   ```bash
   git commit -m "Add: description of your change"
   ```
5. **Push** to your branch:
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Open a Pull Request** and describe what you changed and why.

### Ideas for Contributions

- Add difficulty levels (easy, medium, hard).
- Expand the word list or load words from an external file.
- Add a scoring system or high-score tracker.
- Implement a graphical hangman display using ASCII art.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Contact

- **GitHub:** [NigarMajidzada](https://github.com/NigarMajidzada)

Feel free to open an [issue](https://github.com/NigarMajidzada/Guessing-Game/issues) for questions, suggestions, or bug reports.
