# Import NumPy for random number generation
import numpy as np

# Import Matplotlib for visualization
import matplotlib.pyplot as plt

# -----------------------------------------
# SIMULATION PARAMETERS
# -----------------------------------------

time_steps = 1000        # Total number of time steps
dt = 0.001               # Length of each time step (seconds)
firing_rate = 10         # Average firing rate (Hz)

# List to store spike events
# 1 = spike occurred, 0 = no spike
spikes = []

# -----------------------------------------
# SPIKE GENERATION LOOP
# -----------------------------------------

for _ in range(time_steps):
    # Generate a random number between 0 and 1
    random_number = np.random.rand()

    # Probability of firing during this time step
    if random_number < firing_rate * dt:
        spikes.append(1)
    else:
        spikes.append(0)

# Extract time indices where spikes occurred
spike_times = [i for i, s in enumerate(spikes) if s == 1]

# -----------------------------------------
# PLOT SPIKE TRAIN
# -----------------------------------------

plt.eventplot(spike_times)
plt.title("Neuron Spike Train")
plt.xlabel("Time Step")
plt.ylabel("Spike Event")
plt.show()





