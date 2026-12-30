# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment:Lab 6
- Student name: SARVESWARI A/P VASUTHEVAN
- Matric no: A24CS0185
- Group ID: 
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 30 December 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2026-11-18 10:30
- Tool: Google (2026). Gemini. Retrieved 30 December 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: Can you give me a hint on how to track chunks and headers when streaming a multi-record FASTA file with a generator?
- Output: Suggested keeping a running `current_id` and a list of chunks, yielding when the next header is met.
- Verified by: Tested against visible pytest cases.
- My change: Wrote my own generator loop logic based on the concept.
- Used in: src/bio_io.py (read_fasta)

## Entry 2

- Date: 2026-11-18 10:35
- Tool: Google (2026). Gemini. Retrieved 30 December 2026 from https://gemini.google.com
- Purpose: debug
- Prompt: Why is pytest giving a ModuleNotFoundError for 'batch' when running tests?
- Output: Explained that `src/` needs to be included in the test path and suggested the `-o pythonpath=src` flag.
- Verified by: Ran pytest successfully.
- My change: Used the command flag to configure the test runner path.
- Used in: Test execution workflow

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
