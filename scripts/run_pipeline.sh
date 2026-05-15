#!/bin/bash
set -e
python3 filter.py

bedtools slop -i ../file.bed -g ../hg38.chrom.sizes -l 500 -r 0 -s > ../promoters.bed

bedtools getfasta -fi ../hg38.fa -bed ../promoters.bed -s -name > ../promoters.fasta

sed -i 's/::.*//' ../promoters.fasta

dreg -sequence ../promoters.fasta -pattern "GCGC..GCGC" -outfile ../dreg_output.txt

python3 extract_genes.py

Rscript plot_go.R

echo "Results saved to: ../dotplot.pdf and ../GO_annotation_results.csv"
