from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import random
import time

def qrng_number(num_bits=8, seed=None):
    qc = QuantumCircuit(num_bits, num_bits)
    qc.h(range(num_bits))
    qc.measure(range(num_bits), range(num_bits))

    backend = AerSimulator()
    job = backend.run(qc, shots=1)
    result = job.result()
    counts = result.get_counts(qc)
    quantum_bits = list(counts.keys())[0]

    if seed is not None:
        random.seed(time.time() + seed)
        mask = ''.join(random.choice('01') for _ in range(num_bits))
        quantum_bits = ''.join(str(int(a) ^ int(b)) for a, b in zip(quantum_bits, mask))

    return quantum_bits
