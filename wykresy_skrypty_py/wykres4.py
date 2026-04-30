import matplotlib.pyplot as plt
import os
import glob

seq_file = "data_1.csv"

seq_data = {}

with open(seq_file) as f:
    for line in f:
        parts = line.strip().split(",")
        if len(parts) != 2:
            continue

        n = int(parts[0])
        t = float(parts[1])

        seq_data[n] = t

files = glob.glob("data_*.csv")

plt.figure(figsize=(10, 6))  

for file in files:
    if file == "data_1.csv":
        continue  

    thread = int(file.split("_")[1].split(".")[0])

    x = []
    y = []

    with open(file) as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) != 2:
                continue

            n = int(parts[0])
            t_par = float(parts[1])

            if n in seq_data:
                t_seq = seq_data[n]

                speedup = t_seq / t_par

                x.append(n)
                y.append(speedup)

    plt.plot(x, y, marker='o', label=f"{thread} wątków")


plt.xlabel("Liczba grafów")
plt.ylabel("Speedup")
plt.title("Przyspieszenie (speedup) względem liczby grafów")
plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("speedup.png")
plt.show()