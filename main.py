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

fig, ax = plt.subplots(3, 1)
ax[0].plot(t, signal, label=f'{frequency} Hz Sine Wave')
ax[0].set_title('Generated Sine Wave')
ax[0].set_xlabel('Time (seconds)')
ax[0].set_ylabel('Amplitude')
ax[0].grid(True)
ax[0].legend()

ax[1].plot(freq, np.abs(fourier) * (2.0 / signal.size), label=f'{frequency} Hz Sine Wave')
ax[1].set_title('Generated Sine Wave')
ax[1].set_xlabel('Time (seconds)')
ax[1].set_ylabel('Amplitude')
ax[1].grid(True)
ax[1].legend()

# since 1024 is larger than int(sampling_rate * duration), upsampling is effective
t_hat = np.linspace(0, duration, 1024, endpoint=False)

ffreq = np.fft.rfftfreq(signal.size, d=1/sampling_rate)
DFT_MAT = np.exp((2.0j*np.pi*t_hat[:,None]*ffreq[None,:]))

# np.real((DFT_MAT @ fourier) / signal.size)?
ax[2].plot(t_hat, DFT_MAT @ fourier, label=f'{frequency} Hz Sine Wave')
ax[2].set_title('Generated Sine Wave')
ax[2].set_xlabel('Time (seconds)')
ax[2].set_ylabel('Amplitude')
ax[2].grid(True)
ax[2].legend()
plt.show()


