# snake-game
making snake game using the turtle library


checklist
- [x] board & head
- [x] controls & loop
- [x] food                                (main game finished)
- [x] growth
- [x] collisions & reset
- [ ] score
  - [ ] add `score = 0` variable
  - [ ] increment score when eating an apple
  - [ ] reset score to `0` on collision
- [ ] high score
  - [ ] add `high_score = 0` variable
  - [ ] load from `highscore.txt` on startup (with `try/except` fallback)
  - [ ] update and save to `highscore.txt` when beaten

extra
- [ ] difficulty modes
  - [ ] create config dictionary for Easy / Medium / Hard (`delay` and speed step)
  - [ ] add keybinds (`1`, `2`, `3`) or start menu to select mode
- [ ] gui
  - [ ] add dedicated `pen` turtle for top Score / High Score bar
  - [ ] draw visible border around playfield
  - [ ] add Start / Pause / Game Over text overlays
- [ ] sound effects
  - [ ] add `winsound` eat-apple blip
  - [ ] add game-over sound effect
  - [ ] (optional) add mute toggle
