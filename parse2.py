from Bio import SeqIO
for seq_record in SeqIO.parse("ls_orchid.fasta.gbk", "genbank"):
    print(seq_record.id)
    print(repr(seq_record.seq))
    print(len(seq_record))

