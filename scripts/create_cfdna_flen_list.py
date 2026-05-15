import sys
from collections import defaultdict
import re

bed_dict = defaultdict (list)
bed_in_order = []
bed_flag = defaultdict (lambda : False)
for line in sys.stdin:
    d_loc = [m.start() for m in re.finditer("\t", line)]
    key = line [0:d_loc[3]]
    flen = str (int(line[d_loc[13] + 1: d_loc[14]]) - int(line[d_loc[12] + 1: d_loc[13]]))
    bed_dict[key].append(flen)


    if bed_flag[key] == False:
        bed_in_order.append(key)
        bed_flag[key] = True

for key in bed_in_order:
    lengths = "-".join(bed_dict[key])
    to_write = "\t".join([key, lengths, str(len(bed_dict[key])) ])
    print (to_write)
