import matplotlib.pyplot as plt
import glob

threads = []
times = []

files = glob.glob("data_*.csv")

for file in files:
    t = int(file.split("_")[1].split(".")[0])

    with open(file) as f:
        lines = f.readlines()

        if not lines:
            continue

        last_line = max(lines, key=lambda l: int(l.split(",")[0].strip()))
        parts = last_line.strip().split(",")

        if len(parts) == 2:
            time = float(parts[1])
            threads.append(t)
            times.append(time)

threads, times = zip(*sorted(zip(threads, times)))

t1 = times[0]
speedup = [t1 / t for t in times]

plt.figure(figsize=(10, 6))

plt.plot(threads, speedup, marker='o', linewidth=3, label="Rzeczywiste")

plt.plot(threads, threads, linestyle='--', label="Idealne (y=x)")

plt.xlabel("Liczba wątków")
plt.ylabel("Przyspieszenie (speedup)")
plt.title("Przyspieszenie względem liczby wątków")

plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("speedup.png")
plt.show()