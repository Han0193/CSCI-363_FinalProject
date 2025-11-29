
def read_fasta(file_path):
    """
    Reads a FASTA file and returns a list of dictionaries.
    Each dictionary contains 'header' and 'sequence'.
    """
    sequences = []
    current_seq = {"header": "", "sequence": ""}
    
    try:
        with open(file_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(">"):
                    if current_seq["header"]:
                        sequences.append(current_seq)
                    current_seq = {"header": line[1:], "sequence": ""}
                else:
                    current_seq["sequence"] += line
            if current_seq["header"]:
                sequences.append(current_seq)
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return []
        
    return sequences
