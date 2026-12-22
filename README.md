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
  - [x] create config dictionary for Easy / Medium / Hard (`delay` and speed step)
  - [x] add keybinds (`1`, `2`, `3`) or start menu to select mode
- [x] output score and highscore

extra??

- [ ] gui
  - [ ] add dedicated `pen` turtle for top Score / High Score bar
  - [ ] draw visible border around playfield
  - [ ] add Start / Pause / Game Over text overlays
- [ ] sound effects
  - [ ] add `winsound` eat-apple blip
  - [ ] add game-over sound effect
  - [ ] (optional) add mute toggle
