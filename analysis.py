def calculate_codon_frequency(rna_seq):
  
   #Counts the frequency of each codon in the RNA sequence.
    frequencies = {}
    for i in range(0, len(rna_seq) - 2, 3):
        codon = rna_seq[i:i+3]
        frequencies[codon] = frequencies.get(codon, 0) + 1
    return frequencies

def find_open_reading_frame(rna_seq):
  
    #Returns the start and stop indices of the first ORF (AUG -> Stop).
    start_index = rna_seq.find('AUG')
    if start_index == -1:
        return None, None
        
    stop_codons = ['UAA', 'UAG', 'UGA']
    for i in range(start_index, len(rna_seq) - 2, 3):
        codon = rna_seq[i:i+3]
        if codon in stop_codons:
            return start_index, i + 3 
            
    return start_index, len(rna_seq)
