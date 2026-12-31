#!/usr/bin/env python3
"""
Project 1: DNA Sequence Handling and GC Content Analysis
Reads one or more DNA records from a FASTA file and reports:
- sequence length
- A, T, G, C and ambiguous-base counts
- GC percentage
- nucleotide composition percentages

Usage:
    python sequence_analysis.py human_insulin.fasta
"""

import argparse
import csv
from pathlib import Path

VALID_BASES = set("ATGC")

def read_fasta(path):
    """Return a list of (header, sequence) records from a FASTA file."""
    records = []
    header = None
    chunks = []

    with open(path, "r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    records.append((header, "".join(chunks).upper().replace(" ", "")))
                header = line[1:].strip() or "unnamed_sequence"
                chunks = []
            else:
                if header is None:
                    raise ValueError("Invalid FASTA: sequence data found before a > header.")
                chunks.append("".join(line.split()))

    if header is not None:
        records.append((header, "".join(chunks).upper()))

    if not records:
        raise ValueError("No FASTA records found. Check that the file contains > headers.")
    return records

def analyse(header, sequence):
    counts = {base: sequence.count(base) for base in "ATGC"}
    length = len(sequence)
    gc_count = counts["G"] + counts["C"]
    atgc_count = sum(counts.values())
    ambiguous_count = length - atgc_count

    gc_percent = (gc_count / atgc_count * 100) if atgc_count else 0.0
    composition = {
        base: (counts[base] / length * 100 if length else 0.0)
        for base in "ATGC"
    }

    return {
        "header": header,
        "length_bp": length,
        "A_count": counts["A"],
        "T_count": counts["T"],
        "G_count": counts["G"],
        "C_count": counts["C"],
        "ambiguous_count": ambiguous_count,
        "GC_percent_of_ATGC": round(gc_percent, 2),
        "A_percent_of_total": round(composition["A"], 2),
        "T_percent_of_total": round(composition["T"], 2),
        "G_percent_of_total": round(composition["G"], 2),
        "C_percent_of_total": round(composition["C"], 2),
    }

def main():
    parser = argparse.ArgumentParser(description="Analyse DNA sequences in FASTA format.")
    parser.add_argument("fasta_file", help="Input FASTA file")
    args = parser.parse_args()

    input_path = Path(args.fasta_file)
    if not input_path.is_file():
        raise SystemExit(f"Error: file not found: {input_path}")

    records = read_fasta(input_path)
    results = [analyse(header, seq) for header, seq in records]

    output_path = input_path.with_name(input_path.stem + "_analysis.csv")
    fieldnames = list(results[0].keys())

    with open(output_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("\nDNA SEQUENCE ANALYSIS")
    print("=" * 60)
    for result in results:
        print(f"\nSequence: {result['header']}")
        print(f"Length: {result['length_bp']} bp")
        print("Nucleotide counts:")
        for base in "ATGC":
            print(f"  {base}: {result[base + '_count']}")
        print(f"Ambiguous bases: {result['ambiguous_count']}")
        print(f"GC content (A/T/G/C bases only): {result['GC_percent_of_ATGC']:.2f}%")
    print(f"\nCSV report saved to: {output_path}")

if __name__ == "__main__":
    main()
