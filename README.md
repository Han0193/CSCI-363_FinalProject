# Advanced RNA Splicing and Codon Usage Simulator

This bioinformatics tool simulates the biological processes of RNA splicing and transcription. It is designed to process DNA sequences, remove introns to generate mature mRNA, and transcribe DNA into RNA.

The project is built with a modular design to support future extensions, such as protein translation and codon usage bias analysis.

## Current Features

1. **FASTA Parsing**: Reads DNA sequences and intron sequences from standard FASTA files.
2. **Intron Removal (Splicing)**: Simulates the splicing process by removing specified intron sequences from the primary DNA transcript.
   * *Note: Currently uses sequence-based matching.*
3. **Transcription**: Converts the processed DNA (exons) into RNA sequences (T -> U).
4. **Configurable Workflow**: Supports command-line arguments to skip splicing if the input is already cDNA/mRNA.

## Project Structure

```
RNA_Splicing_Project/
├── main.py              # Entry point. Orchestrates the pipeline and handles CLI args.
├── utils.py             # Utilities for file I/O (FASTA reading).
├── sequence.py          # Core logic for DNA objects, splicing, and transcription.
├── analysis.py          # (Planned) Future module for statistics and comparative analysis.
├── data/                # Input data directory.
│   ├── dna_sequences.fasta  # Input DNA sequences.
│   └── introns.fasta        # Intron sequences to be removed.
└── output/              # Generated results (logs and RNA sequences).
```

## Setup and Usage

### 1. Environment Setup

The project uses standard Python 3 libraries. No external dependencies are currently required.

```bash
# Create and activate a virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Running the Simulator

**Standard Mode (Splicing + Transcription):**
Use this when you have raw DNA and a list of introns to remove.

```bash
python main.py --dna data/dna_sequences.fasta --introns data/introns.fasta
```

**Skip Splicing Mode:**
Use this when your input is already processed mRNA (cDNA) and you only need transcription/translation.

```bash
python main.py --dna data/dna_sequences.fasta --skip-splicing
```

### 3. Outputs

Results are saved to `output/results.txt`, containing:

* Processing logs (original length, processed length).
* The final RNA sequence.

## Next Steps (Handover)

The following modules need to be implemented to complete the project:

1. **Translation (RNA -> Protein)**:

   * Implement a translation function in `sequence.py` or `analysis.py`.
   * Requires a standard **Codon Table**.
   * Handle Start (AUG) and Stop codons.
2. **Data Analysis**:

   * Calculate **Codon Usage Bias** (frequency of each codon).
   * Compare codon usage between different species (e.g., Human vs. E. coli).
