
class DNA:
    def __init__(self, sequence, header=""):
        self.original_sequence = sequence.upper()  # Keep uppercase
        self.header = header
        self.processed_sequence = self.original_sequence 
        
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

    def translate(self, rna_seq=None):
        """
        Translation: Converts RNA sequence to Protein sequence.
        Finds first AUG start codon, translates until stop codon.
        """
        if rna_seq is None:
            rna_seq = self.transcribe()
            
        codon_table = {
            'AUA':'I', 'AUC':'I', 'AUU':'I', 'AUG':'M',
            'ACA':'T', 'ACC':'T', 'ACG':'T', 'ACU':'T',
            'AAC':'N', 'AAU':'N', 'AAA':'K', 'AAG':'K',
            'AGC':'S', 'AGU':'S', 'AGA':'R', 'AGG':'R',
            'CUA':'L', 'CUC':'L', 'CUG':'L', 'CUU':'L',
            'CCA':'P', 'CCC':'P', 'CCG':'P', 'CCU':'P',
            'CAC':'H', 'CAU':'H', 'CAA':'Q', 'CAG':'Q',
            'CGA':'R', 'CGC':'R', 'CGG':'R', 'CGU':'R',
            'GUA':'V', 'GUC':'V', 'GUG':'V', 'GUU':'V',
            'GCA':'A', 'GCC':'A', 'GCG':'A', 'GCU':'A',
            'GAC':'D', 'GAU':'D', 'GAA':'E', 'GAG':'E',
            'GGA':'G', 'GGC':'G', 'GGG':'G', 'GGU':'G',
            'UCA':'S', 'UCC':'S', 'UCG':'S', 'UCU':'S',
            'UUC':'F', 'UUU':'F', 'UUA':'L', 'UUG':'L',
            'UAC':'Y', 'UAU':'Y', 'UAA':'_', 'UAG':'_',
            'UGC':'C', 'UGU':'C', 'UGA':'_', 'UGG':'W',
        }
        
        protein = []
        # Find start codon
        start_index = rna_seq.find('AUG')
        if start_index == -1:
            return ""
            
        # Translate codons
        for i in range(start_index, len(rna_seq), 3):
            codon = rna_seq[i:i+3]
            if len(codon) < 3:
                break
            amino_acid = codon_table.get(codon, 'X')
            if amino_acid == '_': # Stop codon
                break
            protein.append(amino_acid)
            
        return "".join(protein)
