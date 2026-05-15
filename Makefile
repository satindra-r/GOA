.PHONY: run clean

run:
	@echo "Starting the pipeline..."
	cd scripts && export PATH="$(HOME)/miniforge3/bin:$$PATH" && \
	mamba run -n go_enrichment bash -c 'set -e; \
		python3 filter.py; \
		bedtools slop -i ../file.bed -g ../hg38.chrom.sizes -l 500 -r 0 -s > ../promoters.bed; \
		bedtools getfasta -fi ../hg38.fa -bed ../promoters.bed -s -name > ../promoters.fasta; \
		sed -i "s/::.*//" ../promoters.fasta; \
		dreg -sequence ../promoters.fasta -pattern "GCGC..GCGC" -outfile ../dreg_output.txt; \
		python3 extract_genes.py; \
		Rscript plot_go.R \
	'
	@echo "Results saved to: dotplot.pdf and GO_annotation_results.csv"

clean:
	rm -rf human_gene_annotation_filtered.tsv file.bed promoters.bed promoters.fasta dreg_output.txt GO_annotation_results.csv dotplot.pdf gene_list_tss_upstream_with_pattern
