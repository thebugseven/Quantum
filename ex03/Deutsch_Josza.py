from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


n = 4
qc = QuantumCircuit(n + 1, n)
qc.x(n)
qc.h(range(n + 1))

for i in range(n):
	qc.cx(i, n)

qc.h(range(n))

qc.measure(range(n), range(n))

print(qc.draw('mpl'))

sim = Aer.get_backend('aer_simulator')
qc_t = transpile(qc, sim)
job = sim.run(qc_t, shots=500)
result = job.result()
counts = result.get_counts(qc_t)
plot_histogram(counts)
plt.show()