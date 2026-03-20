from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
import matplotlib.pyplot as plt

n = 3
target = '101'

qc = QuantumCircuit(n)

qc.h(n)

qc.x()