#!/bin/bash
zcat -f $1 | sort -k1,1 -k2,2n -k3,3n  > ${3}.tmp.bed
ncols=`head -1 ${3}.tmp.bed | awk '{print NF}'`
ncols_plus_2=`head -1 ${3}.tmp.bed | awk '{print NF + 2}'`

if [ $5 -gt 1 ]
then
    bedtools intersect -a ${3}.tmp.bed -b $2 -sorted -wa -wb  | cut -f1-${ncols},${ncols_plus_2}- | gzip - > ${4}
else
    bedtools intersect -a ${3}.tmp.bed -b $2 -sorted -wa -wb  | gzip - > ${4}
fi

zcat ${4} | python scripts/create_cfdna_flen_list.py | gzip - > $3
rm ${3}.tmp.bed
