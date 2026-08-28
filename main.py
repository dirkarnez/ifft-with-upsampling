import numpy as np
import matplotlib.pyplot as plt

# 1. Define physical properties of the wave
frequency = 5        # Frequency of the wave in Hz (cycles per second)
sampling_rate = 35  # Number of data points collected per second
duration = 1.0       # Total length of the signal in seconds

# 2. Generate time axis using np.linspace or np.arange
# This creates an array of time points from 0 to 'duration'
t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)

# 3. Calculate the sine wave values
# Formula: y = amplitude * sin(2 * pi * frequency * t + phase)
amplitude = 1.0
signal = amplitude * np.sin(2 * np.pi * frequency * t)

fourier = np.fft.rfft(signal)
freq = np.fft.rfftfreq(signal.size, d=(1/sampling_rate))
print(np.abs(fourier))
print(freq)

# 4. Plot the sine wave
plt.figure(figsize=(8, 4))
plt.plot(t, signal, label=f'{frequency} Hz Sine Wave')
plt.title('Generated Sine Wave')
plt.xlabel('Time (seconds)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.legend()
plt.show()
