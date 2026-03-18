import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

# Path to your CSV file
curDir = os.path.dirname(os.path.abspath(__file__))

# pressure = 4400  # Example pressure value
temperature = 300.0  # Example temperature value
adsName = "MFI_SI"
adeName = "methane"
unitCell = "2.2.2"
numberOfInitializationCycles = 5000
# csv_file = os.path.join(curDir, "Output", "System_0", f"All_iterations_{adsName}_{unitCell}_{temperature:.6f}_{pressure}.data")  
# List of CSV files to track
csv_files = [ os.path.join(curDir, "Output", "System_0", f"All_iterations_{adsName}_{unitCell}_{temperature:.6f}_{pressure:.0e}.data") for pressure in [1000000] ]

# Labels for legend (must match number of files)
labels = [f"P={p} Pa" for p in [1000000]]
window_size = 200                     # moving average window

# --- PLOT STYLE ---
plt.style.use("seaborn-v0_8-darkgrid")
colors = plt.cm.tab10.colors

# --- SETUP FIGURE ---
fig, ax = plt.subplots(figsize=(9, 5))
raw_lines = []
avg_lines = []

for i, label in enumerate(labels):
    # Raw trajectory
    raw_line, = ax.plot([], [], lw=1, color=colors[i], alpha=0.4,
                        label=f"{label} (raw)")
    raw_lines.append(raw_line)
    
    # Moving average
    avg_line, = ax.plot([], [], lw=2.5, color=colors[i],
                        label=f"{label} (moving avg)")
    avg_lines.append(avg_line)

# Vertical line marking initialization boundary
ax.axvline(
    x=numberOfInitializationCycles,
    color="red", linestyle="--", linewidth=1.5,
    label="End of Initialization"
)

ax.set_xlabel("Iteration", fontsize=12, fontweight="bold")
ax.set_ylabel("Number of Molecules", fontsize=12, fontweight="bold")
ax.set_title("Live GCMC Simulation Progress", fontsize=14, fontweight="bold", pad=15)
ax.legend(frameon=True, fontsize=9)
ax.grid(True, which="both", linestyle=":", linewidth=0.7)

# --- INIT & UPDATE ---
def init():
    for line in raw_lines + avg_lines:
        line.set_data([], [])
    return raw_lines + avg_lines

def update(frame):
    for i, (file, raw_line, avg_line) in enumerate(zip(csv_files, raw_lines, avg_lines)):
        try:
            df = pd.read_csv(file)
            x = df["Current cycle"].values
            y = df["Number of molecules"].values

            # shift iterations after initialization
            if len(x) > numberOfInitializationCycles:
                x[numberOfInitializationCycles-1:] += numberOfInitializationCycles

            # Raw data
            raw_line.set_data(x, y)

            # Moving average (only if enough points exist)
            if len(y) >= window_size:
                y_avg = pd.Series(y).rolling(window=window_size).mean()
                avg_line.set_data(x, y_avg)
        except Exception as e:
            print(f"Error reading {file}: {e}")

    ax.relim()
    ax.autoscale_view()
    return raw_lines + avg_lines

ani = animation.FuncAnimation(
    fig, update, init_func=init,
    interval=1000, blit=False, cache_frame_data=False
)

plt.tight_layout()
plt.show(block=True)
