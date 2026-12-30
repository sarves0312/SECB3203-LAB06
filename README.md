# SECB3203 Lab 6 - Files and exceptions: bio_io.py and batch.py

Student: SARVESWARI A/P VASUTHEVAN,A24CS0185

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check
    python src/batch.py data/river --out results/cli      # the command-line tool

## What is in this repository
- `src/bio_io.py` : FastaFormatError, read_fasta, read_csv_records, write_csv
- `src/batch.py` : process_directory, read_fastq, mean_phred, main (command-line tool)
- `tests/` : visible tests and my own tests (test_lab06_own.py)
- `data/` : raw synthetic data, read-only (amplicons.fasta, river/, qc_records.csv, reads.fastq)
- `results/` : files the tool writes (not committed)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Exit codes of batch.py
<Write what exit codes 0, 1 and 2 mean, in your own words.>
<Exit Code 0: Success—all files were processed successfully with no rejections. Exit Code 1: Completed with warnings—at least one file was rejected. Exit Code 2: Fatal error—the input path is not a valid folder. >