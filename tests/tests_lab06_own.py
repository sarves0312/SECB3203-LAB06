import pytest
from pathlib import Path
from bio_io import read_fasta, FastaFormatError
from batch import process_directory, main

def test_empty_fasta(tmp_path):
    f = tmp_path / "empty.fasta"
    f.write_text("")
    assert list(read_fasta(f)) == []

def test_missing_fasta_file(tmp_path):
    missing = tmp_path / "missing.fasta"
    with pytest.raises(FileNotFoundError):
        list(read_fasta(missing))

def test_fasta_no_sequence(tmp_path):
    f = tmp_path / "noseq.fasta"
    f.write_text(">gene1\n\n>gene2\nATGC")
    with pytest.raises(FastaFormatError):
        list(read_fasta(f))

def test_main_missing_folder():
    exit_code = main(["nonexistent_folder_xyz"])
    assert exit_code == 2