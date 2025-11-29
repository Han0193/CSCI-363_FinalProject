class DNA:
    def __init__(self, sequence, header=""):
        self.original_sequence = sequence.upper()  # Keep uppercase
        self.header = header
        self.processed_sequence = self.original_sequence  # Initial state
        
    def remove_introns(self, introns):
        """
        Removes given intron sequences from the DNA sequence.
        Note: This uses simple string replacement.
        """
        seq = self.processed_sequence
        for intron in introns:
            intron = intron.upper()
            if intron in seq:
                # Replace all occurrences of the intron
                seq = seq.replace(intron, "")
            else:
                print(f"Warning: Intron '{intron[:10]}...' not found in sequence {self.header}")
        self.processed_sequence = seq
        return seq

    def transcribe(self):
        """
        Transcription: Converts DNA sequence to RNA sequence (T -> U).
        Operates on the processed sequence (after intron removal).
        """
        # Ensure transcription is based on the processed sequence (exons)
        rna_seq = self.processed_sequence.replace("T", "U")
        return rna_seq
