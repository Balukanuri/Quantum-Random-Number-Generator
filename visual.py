from quantum_rng import qrng_number
import numpy as np
from scipy.stats import chisquare
import matplotlib.pyplot as plt
from qiskit.visualization import plot_histogram
def main():
    num_samples = 1000
    samples = [int(qrng_number(8), 2) for _ in range(num_samples)]

    # Histogram
    plt.hist(samples, bins=range(257), edgecolor='black', alpha=0.7)
    plt.title('Quantum RNG Histogram (0-255)')
    plt.xlabel('Value')
    plt.ylabel('Frequency')
    plt.show()

    # Chi-square test
    counts, _ = np.histogram(samples, bins=range(257))
    chi2_stat, p_value = chisquare(counts)

    print(f"Chi-square statistic: {chi2_stat:.2f}")
    print(f"P-value: {p_value:.4f}")

    if p_value > 0.05:
        print("PASS: Distribution looks uniform (fail to reject null hypothesis)")
    else:
        print("FAIL: Distribution likely NOT uniform (reject null hypothesis)")
def runs_test(bits):
    n = len(bits)
    runs = 1
    for i in range(1, n):
        if bits[i] != bits[i-1]:
            runs += 1
    expected_runs = (2*n - 1) / 3
    variance = (16*n - 29) / 90
    z = (runs - expected_runs) / (variance**0.5)
    return z

if __name__ == "__main__":
    main()  