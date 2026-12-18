# Where should I start?

A forward deployed engineer works directly with people who have a problem and helps them put working software into daily use. Start with paper. You can learn the first decision before installing anything.

## Your first five minutes

A librarian asks for a chatbot. Visitors keep asking when the library closes. On Friday the printed sign says 6 pm and the website says 8 pm. What would you do before building anything?

<details><summary>Compare your approach</summary>

Find out who owns the hours, ask about holiday exceptions and correct both sources. Count repeat questions for a week. If updating the sign solves the problem, document that result. A chatbot reading stale hours would make the mistake easier to repeat.
</details>

## Place yourself by doing

Take the first row where you cannot show the evidence. Follow the [numbered lessons](README.md) from there. Return to an earlier lesson whenever a term gets in the way.

| Can you do this without a tutorial? | Start here if unsure |
|---|---|
| Save a text file and find it from a terminal | [00 · Computer basics](00.md) |
| Write a function and test an empty input | [01 · Programming](01.md) |
| Explain why joining a ticket to three events can triple a count | [02 · Data](02.md) |
| Explain a failed web request and reproduce an app setup | [03 · Web](03.md) |
| Compute precision and explain why a model can memorize examples | [05 · Math](05.md) |
| Separate a search failure from an unsupported generated answer | [07 · Language models](07.md) |
| Prevent duplicate writes and unauthorized reads | [10 · Tools](10.md) |
| Design a pilot with a stop rule and an accountable owner | [13 · Production](13.md) |

If all are familiar, attempt [the capstone](17.md) cold. Ask someone to challenge your release decision.

## Routes by experience

- **First computer course or career change** · Do 00–04 in order, then 05–18. Pair each lesson with one small change to an example.
- **Operations, sales or product** · Try 14–15 on paper first. Return to 00–04 and use your own fictional workflow for the remaining lessons.
- **Analyst or data scientist** · Test out of 01–02 and 05–06 if you can solve the exercises. Focus on 03–04 and 07–18.
- **Software, cloud or solutions engineer** · Start at 05, check 03–04 against your deployment experience and spend extra time on 14–15.
- **AI practitioner** · Run the [lab](lab.md), audit 10–13, then lead the workshop in 14. Fill gaps using the project ladder.

## Set up for local practice

1. Download and extract the ZIP. Open the folder containing lab.py. Keep a copy for experiments.
2. Install [Python 3.10 or newer](https://www.python.org/downloads/). On Windows select the launcher if offered. No paid service or account is needed for the labs.
3. In Windows File Explorer type powershell in the folder address bar and press Enter. On macOS open Terminal, type cd followed by a space, drag the folder into the window and press Return. On Linux use Open in Terminal in your file manager.
4. Type the commands below one line at a time. On Windows replace python3 with py. The first line prints your version. The second prints two sets of scores.

```sh
python3 --version
python3 lab.py
```

**Can't open file?** Run `ls` or Windows `dir` and look for lab.py. Open the inner folder if you only see a directory. **Command missing?** Reopen the terminal after installation. **Only a phone?** Work through the paper exercises and videos now. Save the coding checks for a machine with Python.

[Back to the curriculum](README.md)
