"""Log SMART_MAT packets and plot this session when logging stops."""

import asyncio
import csv
from pathlib import Path

import logging_resistance_data_packet as logger


def plot_session(path):
    timestamps, resistances = [], []
    with path.open(newline="") as file:
        rows = csv.reader(file)
        next(rows, None)  # Header
        for row in rows:
            if len(row) == 4:
                timestamps.append(int(row[0]))
                resistances.append(float(row[1]))

    if not timestamps:
        print("No samples received. Nothing to plot.")
        return

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot(timestamps, resistances, marker="." if len(timestamps) == 1 else None)
    ax.set(title="SMART_MAT resistance", xlabel="Device timestamp (ms)",
           ylabel="Resistance (Ω)")
    ax.ticklabel_format(axis="x", style="plain", useOffset=False)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    try:
        asyncio.run(logger.main())
    except KeyboardInterrupt:
        print("Logging stopped.")

    session = Path(logger.log_file)
    if session.exists():
        plot_session(session)
