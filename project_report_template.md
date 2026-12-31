# Project 1 Report: DNA Sequence Handling & GC Content Analysis

**Student:** Neha Yadav  
**Internship:** UpStartInterns – Bioinformatics  
**Dataset:** Human insulin gene (NCBI accession M10039.1)

## Aim
To analyse a publicly available DNA sequence in FASTA format using Python and determine its length, nucleotide composition and GC content.

## Tools and resources
- NCBI Nucleotide database
- FASTA sequence format
- Python 3
- `sequence_analysis.py`

## Procedure
1. Retrieved the Human insulin gene record (M10039.1) from NCBI in FASTA format.
2. Saved the downloaded record as `human_insulin.fasta`.
3. Executed the Python script on the FASTA file.
4. Recorded the generated sequence statistics and CSV output.

## Results
Paste the values printed by your own script here:
- Sequence length: ______ bp
- A count: ______
- T count: ______
- G count: ______
- C count: ______
- Ambiguous bases: ______
- GC content: ______ %

Attach or include the generated `human_insulin_analysis.csv`.

## Interpretation
GC content is the percentage of guanine (G) and cytosine (C) bases among the unambiguous A, T, G and C bases. The nucleotide composition describes the relative abundance of each base in the analysed sequence. Ambiguous symbols such as N are reported separately and excluded from the GC denominator.

## Conclusion
A reusable Python script was developed to parse FASTA records and calculate basic DNA sequence properties. The script can process multiple records in a FASTA file and exports the results to CSV.

## Limitation
This project reports basic sequence statistics only. It does not identify variants, predict gene function, or establish biological significance by itself.
