import argparse
from utils import read_fasta
from sequence import DNA
import analysis

def main():
    parser = argparse.ArgumentParser(description="RNA Splicing and Translation Simulator")
    parser.add_argument("--dna", default="data/dna_intron_dataset.fasta", help="Path to input FASTA file containing DNA and Introns")
    parser.add_argument("--skip-splicing", action="store_true", help="Skip splicing if input is already mRNA/cDNA")
    
    args = parser.parse_args()
    
    # 1. Read Sequences
    print(f"--- Reading Sequences from {args.dna} ---")
    all_data = read_fasta(args.dna)
    
    if not all_data:
        print("No sequences found.")
        return

    # 2. Separate DNA and Introns
    dna_data_list = []
    intron_sequences = []

    for item in all_data:
        # Determine if sequence is intron or DNA based on header
        if "intron" in item["header"].lower():
            intron_sequences.append(item["sequence"])
        else:
            dna_data_list.append(item)
            
    print(f"Loaded {len(dna_data_list)} DNA sequences.")
    print(f"Loaded {len(intron_sequences)} intron sequences.")

    output_file = "output/results.txt"
    
    with open(output_file, "w") as out_f:
        out_f.write("Advanced RNA Splicing Simulator Results\n")
        out_f.write("=======================================\n\n")

        for data in dna_data_list:
            dna = DNA(data["sequence"], data["header"])
            
            log_msg = f"Processing Sequence: {dna.header}\n"
            log_msg += f"Original Length: {len(dna.original_sequence)}\n"
            print(log_msg.strip())
            out_f.write(log_msg)

            # Step 2: Intron Removal (Conditional)
            if not args.skip_splicing and intron_sequences:
                cleaned_seq = dna.remove_introns(intron_sequences)
                msg_step2 = f"--- Removing Introns ---\n"
                msg_step2 += f"Processed Length (Exons only): {len(cleaned_seq)}\n"
                out_f.write(msg_step2)
                print(msg_step2.strip())
            elif args.skip_splicing:
                msg_step2 = f"--- Splicing Skipped (Input treated as processed) ---\n"
                out_f.write(msg_step2)
                print(msg_step2.strip())
            
            # Step 3: Transcription
            rna = dna.transcribe()
            msg_step3 = f"--- Transcription (DNA -> RNA) ---\n"
            msg_step3 += f"RNA Length: {len(rna)}\n"
            msg_step3 += f"Full RNA Sequence:\n{rna}\n"
            out_f.write(msg_step3)
            print(f"Transcription complete. RNA Length: {len(rna)}")

            # Step 4: Translation
            protein = dna.translate(rna)
            msg_step4 = f"--- Translation (RNA -> Protein) ---\n"
            msg_step4 += f"Protein Length: {len(protein)}\n"
            msg_step4 += f"Protein Sequence:\n{protein}\n"
            out_f.write(msg_step4)
            print(f"Translation complete. Protein Length: {len(protein)}")
            
            # Step 5: Analysis
            codon_freq = analysis.calculate_codon_frequency(rna)
            start, stop = analysis.find_open_reading_frame(rna)
            
            msg_step5 = f"--- Analysis ---\n"
            msg_step5 += f"ORF Start: {start}, Stop: {stop}\n"
            msg_step5 += f"Codon Usage (Top 5):\n"
            
            # Sort codons by frequency
            sorted_codons = sorted(codon_freq.items(), key=lambda x: x[1], reverse=True)[:5]
            for codon, count in sorted_codons:
                msg_step5 += f"  {codon}: {count}\n"
            msg_step5 += "-" * 40 + "\n\n"
            
            out_f.write(msg_step5)
            print(msg_step5.strip())

    print(f"\nProcessing complete. Results saved to {output_file}")

if __name__ == "__main__":
    main()
