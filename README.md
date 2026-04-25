Your README file for the "Game of Luck" project is ready. This document is structured to be professional and clear, providing everything a user needs to understand, install, and run your Python game.

[file-tag: code-generated-file-3310705291]

### **Game of Luck - README.md**

**Description**
The "Game of Luck" is a simple, terminal-based competitive dice game for two players. Built in Python, it allows users to compete over three rounds of dice rolls to see who can accumulate the highest score and claim victory.

**Key Features**
* **Two-Player Mode:** Play against a friend locally.
* **Multi-Round Gameplay:** The game consists of 3 distinct rounds of rolling.
* **Modular Design:** The project is organized into separate modules for dice logic, exit sequences, and the main game loop, making it easy to read and maintain.
* **Interactive Interface:** Clear prompts for player names and turn-based dice rolling.

**How to Run**
1.  **Ensure Python is installed:** You will need Python 3.x installed on your system.
2.  **Download the files:** Save `main.py`, `dice.py`, and `exit.py` in the same folder.
3.  **Execute the game:** Open your terminal or command prompt, navigate to the folder, and run:
    ```bash
    python main.py
    ```

**Game Rules**
1.  Choose the "GO" option from the main menu.
2.  Enter the names of the two competing players.
3.  In each of the three rounds, players press "Enter" to roll a standard 6-sided die.
4.  Scores are tallied after each round.
5.  After three rounds, the player with the highest total score is declared the winner!

**File Overview**
* `main.py`: The core engine of the game containing the player setup, round logic, and scoring system.
* `dice.py`: Contains the `dice()` function which handles the random number generation (1-6).
* `exit.py`: A simple utility module to handle the closing message when a player leaves the game.
