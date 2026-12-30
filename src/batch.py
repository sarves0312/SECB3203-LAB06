import argparse
from collections.abc import Iterator
import logging
from pathlib import Path
import sys
from bio_io import FastaFormatError, read_fasta, write_csv


class FastqFormatError(ValueError):
    """Raised when a FASTQ file is malformed."""


def read_fastq(path: str | Path) -> Iterator[tuple[str, str, str]]:
    """Yield (read_id, sequence, quality) for each 4-line FASTQ record."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    non_blank_lines = [l.rstrip("\r\n") for l in lines if l.strip()]

    i = 0
    while i < len(non_blank_lines):
        if i + 3 >= len(non_blank_lines):
            raise FastqFormatError(f"Truncated FASTQ record in {path}")

        l1 = non_blank_lines[i]
        l2 = non_blank_lines[i+1]
        l3 = non_blank_lines[i+2]
        l4 = non_blank_lines[i+3]

        if not l1.startswith("@"):
            raise FastqFormatError(f"FASTQ header must start with '@' in {path}")
        if not l3.startswith("+"):
            raise FastqFormatError(f"FASTQ third line must start with '+' in {path}")
        if len(l2) != len(l4):
            raise FastqFormatError(f"Sequence and quality lengths differ in {path}")

        parts = l1[1:].split()
        read_id = parts[0] if parts else ""
        yield (read_id, l2, l4)
        i += 4

def mean_phred(quality: str, offset: int = 33) -> float:
    """Return the mean Phred score of a quality string as a float."""
    if not quality:
        raise ValueError("Quality string cannot be empty")
    scores = [ord(c) - offset for c in quality]
    return sum(scores) / len(scores)

def process_directory(in_dir: str | Path, out_csv: str | Path, log_path: str | Path | None = None) -> dict[str, Any]:
    """Process every *.fasta file directly inside in_dir."""
    in_dir = Path(in_dir)
    if not in_dir.is_dir():
        raise NotADirectoryError(f"Not a directory: {in_dir}")

    fasta_files = sorted(in_dir.glob("*.fasta"))
    results = []
    processed_count = 0
    rejected_count = 0
    total_records = 0

    logger = logging.getLogger("batch_logger")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    file_handler = None
    if log_path:
        log_path = Path(log_path)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_path, mode="w")
        formatter = logging.Formatter("%(levelname)s %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    try:
        for file_path in fasta_files:
            file_name = file_path.name
            try:
                records = list(read_fasta(file_path))
                if not records:
                    raise FastaFormatError(f"Empty file: {file_path}")
                
                rec_num = len(records)
                processed_count += 1
                total_records += rec_num
                results.append({
                    "file": file_name,
                    "records": rec_num,
                    "status": "processed",
                    "reason": ""
                })
                if log_path:
                    logger.info(file_name)
            except (OSError, UnicodeDecodeError, FastaFormatError) as e:
                rejected_count += 1
                reason = "empty file" if (isinstance(e, FastaFormatError) and "Empty file" in str(e)) or file_path.stat().st_size == 0 else str(e)
                results.append({
                    "file": file_name,
                    "records": 0,
                    "status": "rejected",
                    "reason": reason
                })
                if log_path:
                    logger.warning(file_name)
    finally:
        if file_handler:
            logger.removeHandler(file_handler)
            file_handler.close()

    write_csv(results, out_csv, ["file", "records", "status", "reason"])

    return {
        "processed": processed_count,
        "rejected": rejected_count,
        "records": total_records
    }

def main(argv=None) -> int:
    """Command-line interface entry point."""
    parser = argparse.ArgumentParser(description="Batch process FASTA files.")
    parser.add_argument("in_dir", help="Input directory")
    parser.add_argument("--out", default="results", help="Output directory")

    args = parser.parse_args(argv)
    in_dir = Path(args.in_dir)
    out_dir = Path(args.out)

    if not in_dir.is_dir():
        print(f"Error: {in_dir} is not a valid folder.", file=sys.stderr)
        return 2

    out_csv = out_dir / "processing_log.csv"
    log_path = out_dir / "batch.log"

    try:
        stats = process_directory(in_dir, out_csv, log_path)
        print(f"processed={stats['processed']} rejected={stats['rejected']} records={stats['records']}")
        return 1 if stats["rejected"] > 0 else 0
    except (OSError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())