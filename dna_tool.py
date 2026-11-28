def analyze_dna(sequence):
    # Clean up the input
    seq = sequence.upper().strip()
    
    # 1. Calculate GC Content
    g_count = seq.count('G')
    c_count = seq.count('C')
    gc_content = ((g_count + c_count) / len(seq)) * 100
    
    # 2. Transcribe DNA to mRNA (replace T with U)
    mrna = seq.replace('T', 'U')
    
    # 3. Find Complementary DNA Strand
    complement_map = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    complement = "".join([complement_map[base] for base in seq])
    
    print(f"Original DNA:      5'-{seq}-3'")
    print(f"Complement DNA:    3'-{complement}-5'")
    print(f"Transcribed mRNA:  5'-{mrna}-3'")
    print(f"Length:            {len(seq)} bp")
    print(f"GC Content:        {gc_content:.2f}%")

# Test it with a sample sequence!
sample_dna = "ATGCGTAATCGCTAGCTAGCTA"
analyze_dna(sample_dna)
