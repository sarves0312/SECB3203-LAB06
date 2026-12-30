import csv
from collections.abc import Iterator
from pathlib import Path


class FastaFormatError(ValueError):
    """Raised when a FASTA file is malformed."""


def read_fasta(path: str | Path) -> Iterator[tuple[str, str]]:
    """Yield (record_id, sequence) for EVERY record in a FASTA file."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    current_id = None
    chunks = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line.strip():
                continue

            if line.startswith(">"):
                header = line[1:].strip()
                if not header:
                    raise FastaFormatError(f"Empty header in {path}")
                
                if current_id is not None:
                    seq = "".join(chunks)
                    if not seq:
                        raise FastaFormatError(f"Record {current_id} has no sequence in {path}")
                    yield (current_id, seq)
                    chunks = []

                parts = header.split()
                if not parts:
                    raise FastaFormatError(f"Empty header in {path}")
                current_id = parts[0]
            else:
                if current_id is None:
                    raise FastaFormatError(f"Data before first header in {path}")
                chunks.append(line.strip().upper())

        if current_id is not None:
            seq = "".join(chunks)
            if not seq:
                raise FastaFormatError(f"Record {current_id} has no sequence in {path}")
            yield (current_id, seq)

def read_csv_records(path: str | Path) -> list[dict[str, str]]:
    """Read a CSV file into a list of dictionaries."""
    path = Path(path)
    if not path.exists() or path.stat().st_size == 0:
        return []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

def write_csv(rows: list[dict], path: str | Path, fieldnames: list[str]) -> None:
    """Write rows to a CSV file with a header row in fieldnames order."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)