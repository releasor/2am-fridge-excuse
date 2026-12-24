import os
LINE = "I didn't eat them; I outsourced digestion to the 2 AM version of you."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)






