from quantum_rng import qrng_number
import numpy as np
from scipy.stats import chisquare
from collections import Counter
import math

import dash
from dash import dcc, html, Output, Input
import plotly.graph_objs as go

# Statistical test functions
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

def generate_samples(num_samples=500):
    samples = [int(qrng_number(8), 2) for _ in range(num_samples)]
    counts, _ = np.histogram(samples, bins=range(257))
    chi2_stat, p_value = chisquare(counts)
    all_bits = ''.join(format(x, '08b') for x in samples)
    z_score = runs_test(list(map(int, all_bits)))
    auto_corr = autocorrelation(list(map(int, all_bits)))
    entropy_val = shannon_entropy(samples)

    stats = {
        'Chi-square statistic': f"{chi2_stat:.2f}",
        'P-value': f"{p_value:.4f}",
        'Runs test Z-score': f"{z_score:.2f}",
        'Autocorrelation': f"{auto_corr:.4f}",
        'Shannon Entropy': f"{entropy_val:.4f} bits"
    }

    return samples, stats

# Dash app setup
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Quantum Random Number Generator Dashboard"),
    html.Button("Generate Samples", id="generate-btn", n_clicks=0),
    dcc.Graph(id='histogram'),
    html.Div(id='stats-output', style={'whiteSpace': 'pre-line', 'marginTop': '20px', 'fontSize': '18px'})
])

@app.callback(
    [Output('histogram', 'figure'), Output('stats-output', 'children')],
    [Input('generate-btn', 'n_clicks')]
)
def update_output(n_clicks):
    samples, stats = generate_samples()

    hist_fig = go.Figure(data=[go.Histogram(x=samples, nbinsx=20, marker_color='rgba(50,171,96,0.7)', opacity=0.75)])
    hist_fig.update_layout(title="Quantum RNG Value Distribution", xaxis_title="Value (0–255)", yaxis_title="Frequency", bargap=0.05, template="plotly_dark")

    stats_text = (
        f"Chi-square statistic: {stats['Chi-square statistic']}\n"
        f"P-value: {stats['P-value']}\n"
        + ("PASS: Distribution looks uniform (p > 0.05)" if float(stats['P-value']) > 0.05 else "FAIL: Distribution likely NOT uniform (p ≤ 0.05)") + "\n\n"
        f"Runs test Z-score: {stats['Runs test Z-score']}\n"
        + ("PASS: No evidence of non-randomness in runs test (95% confidence)" if abs(float(stats['Runs test Z-score'])) < 1.96 else "FAIL: Runs test indicates possible non-randomness") + "\n\n"
        f"Lag-1 Autocorrelation: {stats['Autocorrelation']}\n"
        + ("PASS: Low autocorrelation, bits likely independent" if abs(float(stats['Autocorrelation'])) < 0.1 else "FAIL: Significant autocorrelation detected") + "\n\n"
        f"Shannon Entropy per sample: {stats['Shannon Entropy']} (max 8 for 8-bit samples)"
    )

    return hist_fig, stats_text

if __name__ == '__main__':
    app.run(debug=True)
