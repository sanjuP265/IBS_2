from Bio import SeqIO

mapping = {
    'A':'A','G':'A','V':'A','L':'A','I':'A','M':'A',
    'D':'C','E':'C','N':'C','Q':'C',
    'S':'T','T':'T','Y':'T','C':'T',
    'K':'G','R':'G','H':'G','F':'G','P':'G','W':'G'
}

record = SeqIO.read("input.fasta", "fasta")

protein_seq = str(record.seq)

dna_seq = ""
for aa in protein_seq:
    dna_seq += mapping.get(aa, 'A')

print("Protein Sequence:")
print(protein_seq)

print("\nACTG Sequence:")
print(dna_seq)
