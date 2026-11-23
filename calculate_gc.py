seq = "ATGCGATACGCTTGA"
gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
at = (seq.count("A") + seq.count("T")) / len(seq) * 100
print(f"GC Content: {gc:.2f}%")
print(f"AT Content: {at:.2f}%")
