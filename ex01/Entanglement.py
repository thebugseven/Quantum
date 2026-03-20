from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
import matplotlib.pyplot as plt

qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])
sim = Aer.get_backend('aer_simulator')
qc_t = transpile(qc, sim)

job = sim.run(qc_t, shots=500)
result = job.result()
counts = result.get_counts(qc_t)

states = sorted(counts.keys())
probabilities = [counts[state] / 500 for state in states]

fig, ax = plt.subplots()
bars = ax.bar(states, probabilities, color="#1919da", alpha=0.9, edgecolor='black', linewidth=1.2)
ax.set_xlabel('')
ax.set_ylabel('Probabilities')
ax.set_ylim(0, 0.6)
ax.set_xticks(range(len(states)))
ax.set_yticks([0.0, 0.15, 0.30, 0.45, 0.60])

for bar, prob in zip(bars, probabilities):
	height = bar.get_height()
	ax.annotate(f"{prob:.3f}",
				xy=(bar.get_x() + bar.get_width() / 2, height),
				xytext=(0, 3),
				textcoords="offset points",
				ha='center', va='bottom', fontsize=12)

ax.yaxis.grid(True, linestyle='--', color='grey', alpha=0.7)
plt.tight_layout()
plt.show()