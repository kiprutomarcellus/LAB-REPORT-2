try:
    import numpy as np
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Error: matplotlib is not installed. Please install it using: pip install matplotlib")
        raise
except ImportError as e:
    print(f"Error: Required packages not found. Please install them using:")
    print("pip install numpy matplotlib")
    raise

# 1. Component values (Modify these to observe effects on Tau)
R = 2000          # Resistance increased to 2k Ohms
C = 2e-6          # Capacitance increased to 2uF
V = 5             # Initial Voltage in Volts

# Calculate the new time constant (Tau = R * C)
tau = R * C 

# 2. Time vector (Adjusted to ensure we see the full decay)
t = np.linspace(0, 5 * tau, 1000)

# 3. Discharging Formula
Vc = V * np.exp(-t / (R * C))

# 4. Visualization
plt.plot(t, Vc, color='red', label=f'Tau = {tau:.3f}s')
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title("RC Discharging Curve")
plt.legend()
plt.grid(True)
plt.show()
