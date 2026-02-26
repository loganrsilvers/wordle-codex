# wordle-codex
Build a console-based Wordle simulator in Python, where the core gameplay is controlled by a Finite State Machine (FSM) for my AI-programming class at Columbia
# Wordle FSM (Python)

This project is a console-based Wordle simulator where gameplay flow is managed by a Finite State Machine (FSM) in `PlayRound()`.

## How to run

```bash
python3 wordle_fsm.py
```

## FSM states used in `PlayRound()`

- `WORD_ENTRY`
- `CONFIRM`
- `SCORE`
- `IS_WINNER`
- `REVIEW`
- `CONFIRM_AFTER_REVIEW`
- `DISPLAY`

The player gets up to 6 guesses total.

## What I tested

### Manual test 1: Invalid entry loops in WordEntryState
1. Start game and choose `1`.
2. Enter `abc` then `abc123`.
3. Confirm program keeps prompting until exactly 5 letters are entered.

### Manual test 2: Confirm No returns to WordEntryState
1. Start round, enter `grape`.
2. At confirm prompt, type `n`.
3. Confirm game asks for a fresh 5-letter entry again.

### Manual test 3: Win path and display state
1. Start round.
2. Enter `apple`, confirm `y`.
3. Confirm summary shows attempt list, count `1`, and `You Won.`

### Manual test 4: Lose after six attempts
1. Start round.
2. Enter six incorrect 5-letter guesses, confirming each with `y`.
3. Confirm round ends automatically after 6th attempt and displays `You Lost.`

## Notes

- `has_won` is a game condition (boolean), not an FSM state.
- FSM state is represented by the `RoundState` enum.
