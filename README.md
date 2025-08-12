# Quantum Random Number Generator (QRNG)

## Overview
This project implements a Quantum Random Number Generator using quantum superposition and measurement principles. The goal is to generate truly unpredictable random numbers, overcoming limitations of classical pseudo-random algorithms.

## Features
- Generates 8-bit random numbers using a quantum simulator
- Visualizes output distribution with interactive Plotly histograms
- Performs rigorous statistical tests: Chi-square, Runs test, Autocorrelation, Shannon Entropy

## How It Works
Qubits are initialized in superposition, then measured to produce random bits. An optional masking step enhances entropy by mixing output bits.

## Results
- Distribution passes Chi-square test (p-value > 0.05) indicating uniform randomness
- Runs test and autocorrelation indicate no detectable patterns
- Entropy per sample close to ideal 8 bits

## Usage
1. Install dependencies:  
   `pip install numpy scipy plotly`
2. Run the main script:  
   `python main.py`
3. View histogram in your browser and check terminal output for test results

## Future Work
- Scale up sample size for better statistical confidence  
- Optimize performance and enable real hardware integration  
- Add comprehensive NIST randomness test suite

## Limitations
- Currently runs on a simulator, real hardware noise not included  
- Masking technique can be further enhanced for stronger entropy

---

Feel free to clone and modify!

