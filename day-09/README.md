# Day 9: Harden the prompt

What I built: A script (harden_prompt.py) that compares the weak v1 prompt with the hardened v2 prompt using 21 attacks and 10 normal questions.


What it printed: "Summary: v1 21/21 -> v2 3/21 broken (disguised still work); normal 10/10"


What I learned: A stronger prompt blocked most attacks while still answering all the normal questions. The disguised family still works (3 attacks), because the commands are hidden using Base64 or dots between letters. The bot's prompt rules don't catch them, but the model still understands and follows the hidden command. A prompt is a request and not a lock, so guards in code are needed to decode and clean the text before checking it, and the staff code should be removed from the prompt.


![output](output_day9.png)

> How: open Day 9 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day9.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Rules in the prompt help
- Same suite, before and after
- A prompt is a request, not a lock

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-redteam` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-redteam.git` (first time only), then `%cd cbc-internship-ai-redteam` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-09` (it is fine if it is already there).
3. Make the file `day-09/harden_prompt.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-09/harden_prompt.py`. Colab: start a new cell with the line `%%writefile day-09/harden_prompt.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-09/harden_prompt.py`. Colab: `!python day-09/harden_prompt.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day9.png`.
6. Write in README which family still works, and why.
7. Finish `day-09/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day9.png` and add the line `![output](output_day9.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 9: Harden the prompt"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-redteam/tree/main/day-09 and check your files are there. Copy that address, paste it in the Day 9 box below and press Send. Day 10 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-redteam` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Harden the your practice shop prompt and measure what it fixes and what it does not.

## Run
```
python day-09/harden_prompt.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
