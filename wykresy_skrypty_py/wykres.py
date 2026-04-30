import matplotlib.pyplot as plt

threads = [1, 2, 4, 8, 16]

plt.figure(figsize=(10,6))

for t in threads:
    x = []
    y = []

    try:
        with open(f"data_{t}.csv") as f:
            for line in f:
                parts = line.strip().split(",")

                if len(parts) != 2:
                    continue

                n = int(parts[0])
                time = float(parts[1])

                x.append(n)
                y.append(time)

        plt.plot(x, y, marker='o', label=f"{t} wątków")

    except FileNotFoundError:
        print(f"Brak pliku data_{t}.csv")

plt.xlabel("Liczba grafów")
plt.ylabel("Czas [s]")
plt.title("Analiza wydajności OpenMP")
plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("wykres.png") 
plt.show()
