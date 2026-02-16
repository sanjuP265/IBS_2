#3
def transcription(dna_sequence):
    transcription=""
    for base in dna_sequence:
        if base=="T":
            transcription+="U"
        elif base=="A":
            transcription+="A"
        elif base=="T":
            transcription+="T"
        elif base=="C":
            transcription+="C"
        elif base=="G":
            transcription+="G"
    return transcription
dna_sequence="ACGTACGTACGT"
print(transcription(dna_sequence))

#5 by codon table
from Bio.Seq import Seq

def transcription(dna_sequence):
    dna = Seq(dna_sequence)
    return dna.transcribe()

dna_sequence = "ACGTACGTACGT"
print(transcription(dna_sequence))

def translate_rna_to_protein(rna_sequence):

    codon_table = {
        "UUU":"F", "UUC":"F", "UUA":"L", "UUG":"L",
        "CUU":"L", "CUC":"L", "CUA":"L", "CUG":"L",
        "AUU":"I", "AUC":"I", "AUA":"I", "AUG":"M",
        "GUU":"V", "GUC":"V", "GUA":"V", "GUG":"V",

        "UCU":"S", "UCC":"S", "UCA":"S", "UCG":"S",
        "CCU":"P", "CCC":"P", "CCA":"P", "CCG":"P",
        "ACU":"T", "ACC":"T", "ACA":"T", "ACG":"T",
        "GCU":"A", "GCC":"A", "GCA":"A", "GCG":"A",

        "UAU":"Y", "UAC":"Y", "UAA":"*", "UAG":"*",
        "CAU":"H", "CAC":"H", "CAA":"Q", "CAG":"Q",
        "AAU":"N", "AAC":"N", "AAA":"K", "AAG":"K",
        "GAU":"D", "GAC":"D", "GAA":"E", "GAG":"E",

        "UGU":"C", "UGC":"C", "UGA":"*", "UGG":"W",
        "CGU":"R", "CGC":"R", "CGA":"R", "CGG":"R",
        "AGU":"S", "AGC":"S", "AGA":"R", "AGG":"R",
        "GGU":"G", "GGC":"G", "GGA":"G", "GGG":"G"
    }

    protein_sequence = ""

    for i in range(0, len(rna_sequence), 3):
        codon = rna_sequence[i:i+3]
        if len(codon) < 3:
            break
        amino_acid = codon_table.get(codon, 'X')
        if amino_acid == '*':
            break
        protein_sequence += amino_acid

    return protein_sequence


rna_sequence = "AUGGUACAUAGCUGACCUGUUUGGUAUAG"
protein_sequence = translate_rna_to_protein(rna_sequence)

print("RNA Sequence:", rna_sequence)
print("Protein Sequence:", protein_sequence)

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
