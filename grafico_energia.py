import numpy as np
import matplotlib.pyplot as plt

k = 8.99e9
q1 = 1e-6
q2 = 1e-6

distancias = np.linspace(0.10, 1.00, 91)
energia = k * q1 * q2 / distancias

plt.plot(distancias, energia)
plt.title("Energia Potencial Eletrica")
plt.xlabel("Distancia (m)")
plt.ylabel("Energia Potencial (J)")
plt.grid(True)

plt.savefig("energia_potencial.png")
print("Grafico salvo em energia_potencial.png!")
