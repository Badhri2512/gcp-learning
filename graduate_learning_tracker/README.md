# Graduate Learning Tracker

A command‑line tool to track daily learning progress.

## How to run
1. Ensure `learner_progress.json` is in the same folder.
2. Run: `python learning_tracker.py`

## Sample input
The program reads `learner_progress.json` (provided).

## Expected output
- Displays all day records.
- Shows summary (total, completed, pending, average, learning status).
- Shows the lowest‑score day with a revision suggestion.
- Lists pending topics.
- Saves a summary to `learning_summary.json`.

## Error handling
- If `learner_progress.json` is missing, a friendly error is shown.
- If the JSON is invalid, an error is reported.