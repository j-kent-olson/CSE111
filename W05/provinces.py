from pathlib import Path

file_path = Path(__file__).parent / "provinces.txt"

provinces_list = []

with open(file_path, "rt") as txt_file:
    for line in txt_file:
        clean_line = line.strip()
        if clean_line == "AB":
            clean_line = "Alberta"
        provinces_list.append(clean_line)

print(provinces_list)

provinces_list.pop()
provinces_list.pop(0)

count = 0
for province in provinces_list:
    if province == "Alberta":
        count += 1

print(f"Alberta occurs {count} times in the modified list.")