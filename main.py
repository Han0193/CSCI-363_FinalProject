import argparse
from utils import read_fasta
from sequence import DNA

def main():
    parser = argparse.ArgumentParser(description="RNA Splicing and Translation Simulator")
    parser.add_argument("--dna", required=True, help="Path to input DNA/mRNA FASTA file")
    parser.add_argument("--introns", help="Path to introns FASTA file")
    parser.add_argument("--skip-splicing", action="store_true", help="Skip splicing if input is already mRNA/cDNA")
    
    args = parser.parse_args()
    # Usage examples:
    # python main.py --dna data/dna_sequences.fasta --introns data/introns.fasta
    # python main.py --dna data/dna_sequences.fasta --skip-splicing

    # 1. Read Main Sequence
    print(f"--- Reading Sequence from {args.dna} ---")
    dna_data_list = read_fasta(args.dna)
    
    if not dna_data_list:
        print("No sequences found.")
        return

    # 2. Prepare Introns (if splicing is not skipped)
    intron_sequences = []
    if not args.skip_splicing:
        if args.introns:
            print(f"--- Reading Introns from {args.introns} ---")
            introns_data = read_fasta(args.introns)
            intron_sequences = [item["sequence"] for item in introns_data]
            print(f"Loaded {len(intron_sequences)} introns.")
        else:
            print("Warning: Splicing is enabled but no introns file provided (--introns). Assuming no introns to remove.")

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
            # Transcription (T->U) is usually needed even for cDNA inputs in FASTA
            rna = dna.transcribe()
            msg_step3 = f"--- Transcription (DNA -> RNA) ---\n"
            msg_step3 += f"RNA Length: {len(rna)}\n"
            msg_step3 += f"Full RNA Sequence:\n{rna}\n"
            msg_step3 += "-" * 40 + "\n\n"
            
            print(msg_step3.strip()[:200] + "...") 
            out_f.write(msg_step3)

    print(f"\nProcessing complete. Results saved to {output_file}")

if __name__ == "__main__":
    main()
