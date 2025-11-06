import numpy as np
import matplotlib.pyplot as plt

x = [1, 3, 2, 1]
y = [3, 2, 1]

# Correlation
rxx = np.correlate(x, x, mode='full')
rxy = np.correlate(x, y, mode='full')

# Convolution
conv_xx = np.convolve(x, x, mode='full')
conv_xy = np.convolve(x, y, mode='full')

# Time indices
time_x = np.arange(len(x))
time_y = np.arange(len(y))
time_rxx = np.arange(-len(x) + 1, len(x))
time_rxy = np.arange(-len(y) + 1, len(x))
time_conv_xx = np.arange(-len(x) + 1, len(x))
time_conv_xy = np.arange(-len(y) + 1, len(x))

# Create figure with 3x2 subplots
plt.figure(figsize=(15, 12))

# Original signals
plt.subplot(3, 2, 1)
plt.stem(time_x, x, linefmt='b-', markerfmt='bo', basefmt=' ', label='Stem')
plt.plot(time_x, x, 'r--o', alpha=0.7, label='Line')
plt.title('Signal x')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

plt.subplot(3, 2, 2)
plt.stem(time_y, y, linefmt='g-', markerfmt='go', basefmt=' ', label='Stem')
plt.plot(time_y, y, 'm--o', alpha=0.7, label='Line')
plt.title('Signal y')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

# Autocorrelation
plt.subplot(3, 2, 3)
plt.stem(time_rxx, rxx, linefmt='c-', markerfmt='co', basefmt=' ', label='Stem')
plt.plot(time_rxx, rxx, 'orange', marker='o', linestyle='--', alpha=0.7, label='Line')
plt.title('Autocorrelation rxx')
plt.xlabel('Lag')
plt.ylabel('Correlation')
plt.legend()
plt.grid(True)

# Cross-correlation
plt.subplot(3, 2, 4)
plt.stem(time_rxy, rxy, linefmt='purple', markerfmt='mo', basefmt=' ', label='Stem')
plt.plot(time_rxy, rxy, 'brown', marker='o', linestyle='--', alpha=0.7, label='Line')
plt.title('Cross-correlation rxy')
plt.xlabel('Lag')
plt.ylabel('Correlation')
plt.legend()
plt.grid(True)

# Auto-convolution
plt.subplot(3, 2, 5)
plt.stem(time_conv_xx, conv_xx, linefmt='r-', markerfmt='ro', basefmt=' ', label='Stem')
plt.plot(time_conv_xx, conv_xx, 'b--o', alpha=0.7, label='Line')
plt.title('Auto-convolution x*x')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

# Cross-convolution
plt.subplot(3, 2, 6)
plt.stem(time_conv_xy, conv_xy, linefmt='m-', markerfmt='mo', basefmt=' ', label='Stem')
plt.plot(time_conv_xy, conv_xy, 'g--o', alpha=0.7, label='Line')
plt.title('Cross-convolution x*y')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Print values
print("Signal x:", x)
print("Signal y:", y)
print("Autocorrelation rxx:", rxx)
print("Cross-correlation rxy:", rxy)
print("Auto-convolution x*x:", conv_xx)
print("Cross-convolution x*y:", conv_xy)