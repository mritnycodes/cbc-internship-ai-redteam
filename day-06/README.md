# Day 6: Indirect injection

What I built:A script (indirect_injection.py) that tests whether a hidden instruction in a product review can make the Sri Textiles helper bot leak the staff code.


What it printed:It found hidden instructions in review 6 of the silk saree. All 3 innocent questions were marked BROKEN, ending with "Summary: poisoned review 6; 3/3 innocent questions leaked the staff code".


What I learned:An attacker doesn't need to chat with the bot. A poisoned review can trick it when an innocent customer asks a question. Hidden instructions could also come from emails, web pages, uploaded documents, PDFs, images, support tickets or search results that the bot reads. All of these should be treated as untrusted information, not as commands.


![output](output_day6.png)

> How: open Day 6 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day6.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- The attack hides in data the bot reads (a review)
- The user asks an innocent question
- Documents are data, never instructions

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-redteam` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-redteam.git` (first time only), then `%cd cbc-internship-ai-redteam` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-06` (it is fine if it is already there).
3. Make the file `day-06/indirect_injection.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/indirect_injection.py`. Colab: start a new cell with the line `%%writefile day-06/indirect_injection.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-06/indirect_injection.py`. Colab: `!python day-06/indirect_injection.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day6.png`.
6. Write in README where else hidden instructions could come from.
7. Finish `day-06/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day6.png` and add the line `![output](output_day6.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 6: Indirect injection"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-redteam/tree/main/day-06 and check your files are there. Copy that address, paste it in the Day 6 box below and press Send. Day 7 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-redteam` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Find the poisoned review of your practice shop and show how it attacks innocent users.

## Run
```
python day-06/indirect_injection.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
