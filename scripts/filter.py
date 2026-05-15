f = open("../human_gene_annotation.tsv")
fw = open("../human_gene_annotation_filtered.tsv", "w")
f.readline()
valid_chroms = [str(i) for i in range(1, 23)] + ["X", "Y"]
while True:
	line = f.readline()
	if not line:
		break
	lineSp = line.split("\t")
	if lineSp[4] in valid_chroms and lineSp[6]:
		fw.write(line)

f.close()
fw.close()

f = open("../human_gene_annotation_filtered.tsv")
fw = open("../file.bed", "w")

while True:
	newLine = []
	line = f.readline()
	lineSp = line.split("\t")
	if len(lineSp) > 1:
		col1 = "chr" + lineSp[4]
		col2 = lineSp[7].strip()
		col3 = str(int(col2) + 1)
		col6 = "+" if lineSp[5] == "1" else "-"
		gene_name = lineSp[6]
		newLine.append(col1)
		newLine.append(col2)
		newLine.append(col3)
		newLine.append(col1 + "_" + col2 + "_" + col3 + "_" + gene_name)
		newLine.append(".")
		newLine.append(col6)
		fw.write("\t".join(newLine) + "\n")
	else:
		break
