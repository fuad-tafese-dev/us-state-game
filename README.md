# U.S. States Game

This is a small guessing game I made with Python, Turtle and Pandas while learning how to work with CSV files. The game shows a blank map of the United States and asks you to type the name of a state. If you guess right, the state name is written on the map in the correct place.

The state names and their x/y positions on the map come from `50_states.csv`, and I used Pandas to read that file and check the guesses. The map image is `blank_states_img.gif`, shown as the background of the Turtle window.

If you type `Exit`, the game ends and saves the states you missed into a new file called `states_to_learn.csv`, so you can study them later. I liked that part because it made the game actually useful for learning, not just guessing.

## How to run it

```
pip install pandas
python main.py
```

Keep `50_states.csv` and `blank_states_img.gif` in the same folder as `main.py`.

Fuad Tafese — github.com/fuad-tafese-dev
