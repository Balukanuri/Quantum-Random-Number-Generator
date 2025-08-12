import matplotlib.pyplot as plt

def plot_distribution(data, bits=8):
    plt.hist(data, bins=2**bits)
    plt.title(f"QRNG {bits}-bit Output Distribution")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.show(block=True)  # Keeps plot open
