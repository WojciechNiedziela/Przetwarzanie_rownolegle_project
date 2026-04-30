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

        last_line = lines[-1].strip()

        parts = last_line.split(",")

        if len(parts) == 2:
            time = float(parts[1])

            threads.append(t)
            times.append(time)

threads, times = zip(*sorted(zip(threads, times)))

plt.figure(figsize=(10, 6))
plt.plot(threads, times, marker='o', linewidth=3)

plt.xlabel("Liczba wątków")
plt.ylabel("Czas [s]")
plt.title("Skalowanie względem liczby wątków")

plt.grid()
plt.tight_layout()
plt.savefig("threads_vs_time.png")
plt.show()