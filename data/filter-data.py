import json, sys

infile = sys.argv[1]
outfile = sys.argv[2]

dropped = 0
kept = 0
with open(infile, "r", encoding="utf-8") as fin, open(outfile, "w", encoding="utf-8") as fout:
    for line in fin:
        try:
            # Here is where the string -> dict magic happens
            # We do this in order to do dict operations such as .get()
            entry = json.loads(line)
        except json.JSONDecodeError:
            dropped += 1
            continue


        if entry.get("lang") != "Español":
            dropped += 1
            continue

        
        # json.dumps converts the now python object back into a json formatted string.
        # Ensure ascii as false to keep the spanish letters such as ñ.
        fout.write(json.dumps(entry, ensure_ascii=False) + "\n")
        kept+=1
