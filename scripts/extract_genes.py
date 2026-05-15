import os

genes = set()

with open("../dreg_output.txt") as f:
    for line in f:
        if 'Sequence:' in line and 'from:' in line:
            try:
                part = line.split()[2]
                gene_name = part.split('_')[-1]
                genes.add(gene_name)
            except IndexError:
                continue

out_dir = "../gene_list_tss_upstream_with_pattern"
os.makedirs(out_dir, exist_ok=True)
out_file = os.path.join(out_dir, "optimal_site_nrf1_in_hg38_tss_upstream_500.genes.tsv")

with open(out_file, "w") as fw:
    for g in sorted(genes):
        fw.write(f"{g}\n")
