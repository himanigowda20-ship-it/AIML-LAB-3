import csv

with open(r"C:\Users\thasm\Downloads\workload_data.csv", "r") as file:
    data = list(csv.reader(file))

header = data[0]
rows = data[1:]

hypothesis = ["Ø"] * (len(header) - 1)

for row in rows:
    if row[-1] == "Yes":
        if hypothesis[0] == "Ø":
            hypothesis = row[:-1]
        else:
            for i in range(len(hypothesis)):
                if hypothesis[i] != row[i]:
                    hypothesis[i] = "?"
    print(hypothesis)

print("\nFinal Hypothesis:", hypothesis)