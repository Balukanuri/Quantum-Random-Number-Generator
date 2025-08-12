from quantum_rng import qrng_number
import numpy as np
from scipy.stats import chisquare
import plotly.graph_objects as go
import webbrowser
import tempfile
from collections import Counter
import math
from qiskit.visualization import histogram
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

def autocorrelation(bits):
    n = len(bits)
    bits = np.array(bits)
    mean = np.mean(bits)
    numerator = np.sum((bits[:-1] - mean) * (bits[1:] - mean))
    denominator = np.sum((bits - mean)**2)
    return numerator / denominator if denominator != 0 else 0

def shannon_entropy(data):
    counts = Counter(data)
    total = len(data)
    entropy = 0
    for count in counts.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy

def main():
    num_samples = 500
    samples = []
    
    print("Quantum Random Number Generator Demo\n")
    print(f"{'No.':<5} {'Binary':<15} {'Decimal'}")
    print("-" * 40)
    
    # Generate samples
    for i in range(1, num_samples + 1):
        num = int(qrng_number(8), 2)  # binary to int
        binary_str = format(num, '08b')
        print(f"{i:<5} {binary_str:<15} {num}")
        samples.append(num)
    
    # Plot histogram with Plotly
    fig = go.Figure(data=[
        go.Histogram(
            x=samples,
            nbinsx=20,
            marker_color='rgba(50, 171, 96, 0.7)',
            opacity=0.75
        )
    ])
    fig.update_layout(
        title="Quantum RNG Value Distribution",
        xaxis_title="Value (0–255)",
        yaxis_title="Frequency",
        bargap=0.05,
        template="plotly_dark"
    )
    
    # Save HTML and open in browser
    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp:
        fig.write_html(tmp.name)
        webbrowser.open(f"file://{tmp.name}")
    
    # Statistical tests
    counts, _ = np.histogram(samples, bins=range(257))
    chi2_stat, p_value = chisquare(counts)
    
    print("\nStatistical Test Results:")
    print(f"Chi-square statistic: {chi2_stat:.2f}")
    print(f"P-value: {p_value:.4f}")
    if p_value > 0.05:
        print("PASS: Distribution looks uniform (fail to reject null hypothesis)")
    else:
        print("FAIL: Distribution likely NOT uniform (reject null hypothesis)")
    
    all_bits = ''.join(format(x, '08b') for x in samples)
    
    z_score = runs_test(list(map(int, all_bits)))
    print(f"Runs test Z-score: {z_score:.2f}")
    if abs(z_score) < 1.96:
        print("PASS: No evidence of non-randomness in runs test (95% confidence)")
    else:
        print("FAIL: Runs test indicates possible non-randomness")
    
    auto_corr = autocorrelation(list(map(int, all_bits)))
    print(f"Lag-1 Autocorrelation: {auto_corr:.4f}")
    if abs(auto_corr) < 0.1:
        print("PASS: Low autocorrelation, bits likely independent")
    else:
        print("FAIL: Significant autocorrelation detected")
    
    entropy_val = shannon_entropy(samples)
    print(f"Shannon Entropy per sample: {entropy_val:.4f} bits (max 8 for 8-bit samples)")

if __name__ == "__main__":
    main()