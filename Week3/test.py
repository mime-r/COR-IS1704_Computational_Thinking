uncompressed = input("Enter word> ")
compressed = ""
last = None
count = 1

for ch in uncompressed:
    if ch == last:
        count += 1
    else:
        if last is not None:      # flush finished run
            compressed += f"{last}{count}"
        last, count = ch, 1       # start new run

if last is not None:              # flush last run
    compressed += f"{last}{count}"

print(compressed)

from itertools import groupby

compressed = "".join([f"{key}{sum(1 for _ in group)}" for key, group in groupby(uncompressed)])
print(compressed)