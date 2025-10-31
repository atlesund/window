from re import escape
import json, sys
from collections import Counter

# Used to give arguments at runtime
# run by "python read-data.py es-extract.jsonl"
infile = sys.argv[1] 
# Using counter to count number of occurences
pos_count = Counter()

lang = "es"
n = 0

# Instead of using f.open and f.close, we use with
with open(infile, "r", encoding="utf-8") as f:
    for line in f:
        n += 1
        try:
            l = json.loads(line)
        except json.JSONDecodeError:
            continue
        
        if l.get("lang_code") != lang:
            continue
        pos = l.get("pos") or "UNKNOWN" 
        pos_count[pos] += 1


print(f"Total part of speaks: {sum(pos_count.values())}")
for pos, c in pos_count.most_common():
    print(f"{pos:20s}{c}")

# OUTPUT:
#
# Total part of speaks: 849546
# verb                  647483
# noun                  74332
# adj                   50193
# participle            33681
# name                  32278
# phrase                6816
# adv                   1997
# intj                  669
# suffix                618
# abbrev                378
# proverb               279
# prefix                214
# num                   187
# pron                  142
# unknown               71
# conj                  61
# character             57
# prep                  54
# article               14
# contraction           14
# symbol                4
# particle              1
# syllable              1
# postp                 1
# infix                 1
