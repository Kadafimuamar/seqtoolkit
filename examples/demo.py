"""Quick demo: python examples/demo.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from seqtoolkit import gc_content, reverse_complement, translate, parse_fasta

fasta = ">example_gene\nATGGCTTAA\n>example2\nATGCATGC\n"
for header, seq in parse_fasta(fasta):
    print(header, seq, "GC=", round(gc_content(seq), 3),
          "revcomp=", reverse_complement(seq), "protein=", translate(seq))
