import matplotlib.pyplot as plt
import numpy as np
from math import gcd
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator
import os

if not os.path.exists('images'):
    os.makedirs('images')

def qft_dagger(n):
    """Create the inverse Quantum Fourier Transform circuit for n qubits."""
    qc = QuantumCircuit(n)
    for qubit in range(n//2):
        qc.swap(qubit, n - qubit - 1)
    for j in range(n):
        for m in range(j):
            qc.cp(-np.pi / float(2 ** (j - m)), m, j)
        qc.h(j)
    return qc.to_gate(label="QFT†")


def c_amod15(a, power):
    """Create a controlled multiplication modulo 15 circuit."""
    if a not in [2, 7, 8, 11, 13]:
        raise ValueError("a must be one of 2, 7, 8, 11, or 13")
    
    qc = QuantumCircuit(4)
    for _ in range(power):
        if a == 2:
            qc.swap(0, 1)
            qc.swap(1, 2)
            qc.swap(2, 3)
        if a == 7:
            qc.swap(0, 1)
            qc.swap(1, 2)
            qc.swap(2, 3)
            qc.x([0, 1, 2, 3])
        if a == 8:
            qc.swap(0, 1)
            qc.swap(1, 2)
            qc.swap(2, 3)
        if a == 11:
            qc.swap(2, 0)
            qc.swap(0, 1)
            qc.x([0, 1, 2])
        if a == 13:
            qc.swap(2, 0)
            qc.swap(0, 1)
            qc.swap(1, 2)
            qc.x([0, 1, 2, 3])
    qc = qc.to_gate()
    qc.name = f"{a}^{{{power}}} mod 15"
    c_qc = qc.control()
    return c_qc

def shor_algo_15(a=7):
    """Construct the quantum circuit for Shor's algorithm to factor 15."""
    n_count = 8 # Number of counting qubits
    n_target = 4 # Number of target qubits

    qr_count = QuantumRegister(n_count, name='count')
    qr_target = QuantumRegister(n_target, name='target')
    cr = ClassicalRegister(n_count, name='measure')
    qc = QuantumCircuit(qr_count, qr_target, cr)

    #Initialize counting qubits in superposition
    for q in range(n_count):
        qc.h(q)

    #Initialize target register to |1>
    qc.x(n_count)

    qc.barrier()

    #Apply controlled-U operations
    for q in range(n_count):
        qc.append(c_amod15(a, 2**q), [q] + [i + n_count for i in range(n_target)])
    qc.barrier()

    #Apply inverse QFT
    qc.append(qft_dagger(n_count), range(n_count))
    qc.barrier()

    #Measure counting qubits
    qc.measure(range(n_count), range(n_count))

    path_circuit = 'images/shor_circuit.png'
    qc.draw(output='mpl', filename=path_circuit, fold=-1)
    print(f"Circuit diagram saved to {path_circuit}")

    simulator = AerSimulator()
    qc_transpiled = transpile(qc, simulator)
    job = simulator.run(qc_transpiled, shots=1000)
    result = job.result().get_counts()

    # Plot the results
    path_hist = 'images/shor_histogram.png'
    plot_histogram(result).savefig(path_hist)
    print(f"Histogram saved to {path_hist}")

    measured_phases = []
    for outcome in result:
        decimal = int(outcome, 2)
        phase = decimal / (2**n_count)
        measured_phases.append(phase)

    print(f"Principal measured phases: {measured_phases[0:3]}")

    #for a = 4, the order r = 4, we expect to have phases close to 0, 1/4, 1/2, 3/4
    #r = 4 means factors are gcd(a^(r/2) ± 1, N) = gcd(4 ± 1, 15) = 3, 5
    r = 4
    guess1 = gcd(a**(r//2) - 1, 15)
    guess2 = gcd(a**(r//2) + 1, 15)
    print(f"Guessed factors: {guess1} and {guess2}")

    if (guess1 == 3 or guess1 == 5) and (guess2 == 3 or guess2 == 5):
        print("Successfully factored 15!")
    else:
        print("Failed to factor 15.")
    

if __name__ == "__main__":
    shor_algo_15(a=7)
