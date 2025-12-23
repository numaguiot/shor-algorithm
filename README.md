# Shor's Algorithm (Integer Factorization)

A simulation of **Shor's Algorithm** using **IBM Qiskit**. This project demonstrates the most famous quantum algorithm, capable of factoring integers exponentially faster than the best known classical algorithms.

This implementation targets the number **N = 15**, successfully finding its prime factors **3** and **5**.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-6a0dad)
![Status](https://img.shields.io/badge/Result-N%3D15_Factorized-success)

## Overview

RSA encryption, which secures the internet, relies on the difficulty of factoring large numbers.
* **Classical Approach:** Hard. The time required grows exponentially with the size of the number.
* **Quantum Approach (Shor):** Efficient. It uses Quantum Phase Estimation to find the **period** of a modular function, which reveals the factors.

## Theoretical Background

Shor's algorithm works by turning the factorization problem into a **Period Finding** problem for the function:
$$f(x) = a^x \pmod N$$

1.  **Superposition:** We create a superposition of all possible exponents $x$.
2.  **Oracle:** We apply the modular exponentiation $U|y\rangle = |y \cdot a^x \pmod N\rangle$.
3.  **Interference:** We use the **Inverse Quantum Fourier Transform (QFT†)** to interfere the states. The constructive interference happens only at phases corresponding to the period $r$.
4.  **Classical Post-Processing:** Once $r$ is found, the factors are calculated using $GCD(a^{r/2} \pm 1, N)$.

## The Implementation (N=15)

We chose to factor **N = 15** using a random guess **a = 7**.

### The Circuit
The generated circuit uses **8 counting qubits** (for precision) and **4 target qubits** (to store the modulo 15 state).

![Shor Circuit](images/shor_circuit.png)

1.  **Left (Initialization):** A column of **Hadamard gates (H)** on the top 8 qubits creates a uniform superposition of all possible exponents. The bottom register is initialized to state $|1\rangle$ (Blue X gate).
2.  **Middle (The Oracle):** The "staircase" pattern represents the **Controlled Modular Exponentiation**. Each block performs $7^{2^j} \pmod{15}$. This entangles the counting register with the target register.
3.  **Right (Interference):** The block labeled **QFT†** (Inverse Quantum Fourier Transform) decodes the period from the quantum amplitudes.
4. **Measurement:** Finally, the counting qubits are measured to extract the phase information.


## Results & Analysis

The simulation (1000 shots) produced the following histogram:

![Shor Histogram](images/shor_histogram.png)

### 1. Reading the Phase
We see 4 distinct peaks at indices: 0, 64, 128, 192.
Taking the peak at **64** (with 8 qubits, total states = 256):
$$Phase = \frac{64}{256} = 0.25 = \frac{1}{4}$$

Therefore, the period is **r = 4**.

### 2. Calculating the Factors
With $N=15, a=7, r=4$, we compute the Greatest Common Divisor (GCD):
1.  $GCD(a^{r/2} - 1, N) = GCD(7^2 - 1, 15) = GCD(48, 15) = \mathbf{3}$
2.  $GCD(a^{r/2} + 1, N) = GCD(7^2 + 1, 15) = GCD(50, 15) = \mathbf{5}$

**Conclusion:** The algorithm successfully found the factors **3** and **5**.

## A Note on Scalability
Why factor 15 and not 21 or 35?
Simulating Shor's algorithm on a classical computer is extremely memory-intensive because the state vector size doubles with each qubit. Factoring 15 requires ~12 qubits. Factoring 21 would require significantly more RAM and simulation time than a standard laptop can handle, although the quantum logic remains identical.

## Installation & Usage

### Prerequisites
* Python 3.10+
* Qiskit 1.0+

### Setup
```bash
# Clone the repository
git clone https://github.com/numaguiot/shor-algorithm.git
cd shor-algorithm

# Create virtual env
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install qiskit qiskit-aer matplotlib
```

### Running the Simulation
```bash
python shor_algorithm.py
```

## Author 
**Numa Guiot**
- [LinkedIn](https://www.linkedin.com/in/numaguiot/)
- Build with IBM Qiskit

## License
Academic Project - Open Source (MIT License)