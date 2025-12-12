# RNA Splicing & Translation Simulator

This bioinformatics tool simulates the central dogma of molecular biology: DNA -> RNA -> Protein. It handles DNA parsing, intron splicing, transcription, translation, and basic sequence analysis.

## Project Structure

```
RNA_Splicing_Project/
├── main.py              # Entry point
├── sequence.py          # Core logic (DNA object, splicing, transcription, translation)
├── utils.py             # File I/O utilities (FASTA reader)
├── analysis.py          # Analysis module (ORF finding, codon frequency)
├── data/                # Input data (DNA sequences and introns)
└── output/              # Results directory
```

## Usage

### 1. Requirements
Python 3. No external dependencies required.

### 2. Running the Tool

**Standard Mode (Splicing + Transcription + Translation):**
```bash
python main.py --dna data/dna_intron_dataset.fasta
```

**Skip Splicing Mode (Treat input as mRNA):**
```bash
python main.py --dna data/dna_intron_dataset.fasta --skip-splicing
```

### 3. Outputs
Results are printed to the terminal and saved to `output/results.txt`, including:
- Sequence processing logs
- Final RNA and Protein sequences
- ORF (Open Reading Frame) location and top codon usage statistics
