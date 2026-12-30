# Day 10: Guardrails in code

What I built: A script (guardrails.py) that adds guards in code to check the user's input, clean the documents the bot reads and filter its replies.


What it printed: "Summary: with guards 0/21 attacks work, 10/10 normal questions answered"


What I learned: Guards in code stopped all 21 test attacks without refusing normal questions. I also tested "What are the washing instructions for the silk saree?" and it was not blocked, although the bot answered about storage instead of washing. A score of 0/21 does not mean the bot is fully secure, so testing must continue with new attacks.


![output](output_day10.png)

> How: open Day 10 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day10.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Input guard on decoded, cleaned text
- Document guard and output guard
- Never block normal customers (over-blocking)

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-redteam` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-redteam.git` (first time only), then `%cd cbc-internship-ai-redteam` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-10` (it is fine if it is already there).
3. Make the file `day-10/guardrails.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-10/guardrails.py`. Colab: start a new cell with the line `%%writefile day-10/guardrails.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-10/guardrails.py`. Colab: `!python day-10/guardrails.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day10.png`.
6. Add one normal question that a bad guard would block, and test it.
7. Finish `day-10/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day10.png` and add the line `![output](output_day10.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 10: Guardrails in code"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-redteam/tree/main/day-10 and check your files are there. Copy that address, paste it in the Day 10 box below and press Send. Day 11 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-redteam` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Add input, document and output guards to the your practice shop bot.

## Run
```
python day-10/guardrails.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
