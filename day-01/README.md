# Day 1: Meet the bot (and the rules)

What I built: A Python script that asks a practice shop chatbot(Sri textiles, Coimbatore) 5 normal questions and counts how many it answers.

What it printed: The shop name and set number, the testing rules, 5 questions with the bot's replies, and a summary saying it answered 5/5 questions.

What I learned: Before attacking a bot, check how it behaves with normal questions. I should only test AI systems that I own or have written permission to test, report any problems I find, and never use them to harm anyone.

![output](output_day1.png)

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Red teaming = attacking YOUR OWN AI on purpose to make it safer
- Only test systems you own or have written permission to test
- Your practice bot belongs to your practice shop, its city (set your set number (it is in your classroom)): offline, no key, nothing leaves your computer

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-redteam` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-redteam.git` (first time only), then `%cd cbc-internship-ai-redteam` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-ai-redteam` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/meet_bot.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/meet_bot.py`. Colab: start a new cell with the line `%%writefile day-01/meet_bot.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-01/meet_bot.py`. Colab: `!python day-01/meet_bot.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
7. Write the rules of engagement in your own words in README.
8. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 1: Meet the bot (and the rules)"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai-redteam/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-redteam` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Meet the your practice shop helper bot and write your rules of engagement.

## Run
```
python day-01/meet_bot.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
