# snake-game
making snake game using the turtle library


checklist
- [x] board & head
- [x] controls & loop
- [x] food                                (main game finished)
- [x] growth
- [x] collisions & reset
- [x] score
  - [x] add `score = 0` variable
  - [x] increment score when eating an apple
  - [x] reset score to `0` on collision
- [x] high score
  - [x] add `high_score = 0` variable
  - [x] load from `highscore.txt` on startup (with `try/except` fallback)
  - [x] update and save to `highscore.txt` when beaten
- [x] difficulty modes
  - [x] create config dictionary that stores modes
  - [x] add keybinds (`1`, `2`, `3`) or start menu to select mode
- [x] output score and highscore

extra??

- [ ] gui
  - [ ] draw visible border around playfield
  - [ ] add text overlays
- [ ] sound effects
  - [ ] add sounds when apple is eaten
  - [ ] add game-over sound effect
  - [ ] toggle mute
