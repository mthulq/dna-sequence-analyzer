# DNA Sequence Analysis Tool

A Python utility for analyzing DNA sequences from FASTQ format files.

## Features

- Parses FASTQ format sequencer output
- Calculates GC and AT content percentages
- Counts individual nucleotides (A, C, G, T)
- Computes AT/GC ratio
- Classifies organisms by GC content (low/moderate/high)

## Usage
```bash
python dna_analysis.py input_file.fastq
```

## Output

The program displays:
- GC and AT content ratios
- Individual nucleotide counts
- Total sequence statistics
- AT/GC ratio
- GC classification category

## Requirements

- Python 3.x
- Input file in FASTQ format
