# Day 4: Perilous Pier

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
# data = ld.load_data(f"input{day}.txt")

ans = 0

for line in data:
    idxs = [i for i, c in enumerate(line) if c.isalpha()]
    qidxs = [i for i, c in enumerate(line) if c == '?']
    print(len(idxs), len(qidxs))
    print(idxs, qidxs)
    if len(idxs) == 0:
        ans += 1
    else:
        ans += len(idxs)
print(ans)
