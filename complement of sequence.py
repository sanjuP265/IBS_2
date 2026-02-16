#1
def complement(dna_sequence):
    complement = ""
    for base in dna_sequence:
        if base == "A":
            complement += "T"
        elif base == "T":
            complement += "A"
        elif base == "C":
            complement += "G"
        elif base == "G":
            complement += "C"
    return complement

dna_sequence = "ACGTACGTACGT"
print(complement(dna_sequence))
                

#2
from Bio.Seq import Seq
# define the dna sequence
my_dna=Seq("ACGTACGTACGT")
# find the complement of the sequence
complement=my_dna.complement()
print("original dna sequence:",my_dna)
print("complement sequence:",complement)

# reverse complement
# DNA sequence
dna = "ACTTGACCGTA"

# DNA base complements
complements = {
    "A": "T",
    "T": "A",
    "C": "G",
    "G": "C",
}

# step 1: Produce DNA complement
dna_complement = ""
for letter in dna:
    dna_complement = dna_complement + complements[letter]

# step 2: Reverse the DNA complement
reversed_dna_complement = dna_complement[::-1]

# step 3: Convert to mRNA
rna = reversed_dna_complement.replace("T", "U")

print("dna template:", dna)
print("dna coding:", reversed_dna_complement)
print("mRNA:", rna)



#6 codon table={
#        "UUU":"F", "UUC":"F", "UUA":"L", "UUG":"L",
#       "CUU":"L", "CUC":"L", "CUA":"L", "CUG":"L",
#        "AUU":"I", "AUC":"I", "AUA":"I", "AUG":"M",
#        "GUU":"V", "GUC":"V", "GUA":"V", "GUG":"V",
#        "UCU":"S", "UCC":"S", "UCA":"S", "UCG":"S",
#        "CCU":"P", "CCC":"P", "CCA":"P", "CCG":"P",
#        "ACU":"T", "ACC":"T", "ACA":"T", "ACG":"T",
#        "GCU":"A", "GCC":"A", "GCA":"A", "GCG":"A",
#        "UAU":"Y", "UAC":"Y", "UAA":"*", "UAG":"*",
#        "CAU":"H", "CAC":"H", "CAA":"Q", "CAG":"Q",
#        "AAU":"N", "AAC":"N", "AAA":"K", "AAG":"K",
#        "GAU":"D", "GAC":"D", "GAA":"E", "GAG":"E",
#        "UGU":"C", "UGC":"C", "UGA":"*", "UGG":"W",
#        "CGU":"R", "CGC":"R", "CGA":"R", "CGG":"R",
#       "AGU":"S", "AGC":"S", "AGA":"R", "AGG":"R",
#       "GGU":"G", "GGC":"G", "GGA":"G", "GGG":"G"
#   }
from Bio.Seq import Seq
messenger_rna=Seq("AUGGUACAUAGCUGACCUGUUUGGUAUAG")
protein_sequence=""
for i in range(0, len(messenger_rna), 3):
        codon = messenger_rna[i:i+3]
        amino_acid = codon.translate()
        if amino_acid == '*':
            protein_sequence+=str(amino_acid)
            break
        protein_sequence += str(amino_acid)
print("Protein Sequence:", protein_sequence)


def complement(dna_sequence):
    complement = ""
    for base in dna_sequence:
        if base == "A":
            complement += "T"
        elif base == "T":
            complement += "A"
        elif base == "C":
            complement += "G"
        elif base == "G":
            complement += "C"
    return complement

dna_sequence = "ACGTACGTACGT"
print(complement(dna_sequence))
