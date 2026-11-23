seq = "ATGCGATACGCTTGA"
gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
print(f"GC Content: {gc:.2f}%")
