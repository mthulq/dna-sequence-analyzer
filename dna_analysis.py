# dna_analysis.py

"""
DNA Sequence Analysis Tool

This program reads DNA sequencer output in FASTQ format and computes 
statistics including GC content, AT content, and nucleotide counts.

Usage:
    python dna_analysis.py <input_file.fastq>
"""

import sys


def filename_to_string(dna_filename):
    """
    Convert FASTQ file contents into a string of nucleotides.
    
    Args:
        dna_filename: Path to a FASTQ format file
        
    Returns:
        String containing concatenated nucleotide sequences
        
    Note:
        Reads every fourth line starting from line 2, which contains
        the nucleotide sequences in standard FASTQ format.
    """
    inputfile = open(dna_filename)
    seq = ""
    line_num = 0

    for line in inputfile:
        line_num = line_num + 1
        if line_num % 4 == 2:
            line = line.rstrip()
            seq = seq + line
            
    inputfile.close()
    return seq


def classify(gc_content):
    """
    Classify GC content level.
    
    Args:
        gc_content: Float representing the GC content ratio
        
    Returns:
        String classification: "low" (< 0.35), "moderate" (0.35-0.58), 
        or "high" (> 0.58)
    """
    if gc_content > 0.58:
        return 'high'
    elif gc_content < 0.35:
        return 'low'
    else:
        return 'moderate'


def main():
    """Main program execution."""
    if len(sys.argv) < 2:
        print("You must supply a file name as an argument when running this program.")
        sys.exit(2)

    file_name = sys.argv[1]
    nucleotides = filename_to_string(file_name)

    # Initialize counters
    total_count = 0
    a_count = 0
    c_count = 0
    g_count = 0
    t_count = 0

    # Count each nucleotide type
    for base in nucleotides:
        total_count += 1
        if base == 'A':
            a_count += 1
        elif base == 'C':
            c_count += 1
        elif base == 'G':
            g_count += 1
        elif base == 'T':
            t_count += 1

    sum_counts = a_count + c_count + g_count + t_count
    
    # Calculate content ratios
    gc_content = float(g_count + c_count) / sum_counts
    at_content = float(a_count + t_count) / sum_counts
    at_gc_ratio = (a_count + t_count) / (g_count + c_count)

    # Display results
    print('GC-content:', gc_content)
    print('AT-content:', at_content)
    print('G count:', g_count)
    print('C count:', c_count)
    print('A count:', a_count)
    print('T count:', t_count)
    print('Sum of G+C+A+T counts:', sum_counts)
    print('Total count:', total_count)
    print('Length of nucleotides:', len(nucleotides))
    print('AT/GC Ratio:', at_gc_ratio)
    print('GC Classification:', classify(gc_content), 'GC content')

    assert total_count == len(nucleotides), "total_count != length of nucleotides"


if __name__ == "__main__":
    main()
