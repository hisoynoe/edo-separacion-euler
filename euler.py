import numpy as np
import matplotlib.pyplot as plt

def f(t, y):
    return 2 * y

def solucion_exacta(t):
    return np.exp(2 * t)

def metodo_euler(f, t0, y0, t_fin, h):
    n_pasos = int(round((t_fin - t0) / h))
    t_vals = [t0]
    y_vals = [y0]

    t = t0
    y = y0

    for _ in range(n_pasos):
        y = y + h * f(t, y)
        t = round(t + h, 10)
        t_vals.append(t)
        y_vals.append(y)

    return np.array(t_vals), np.array(y_vals)


if __name__ == "__main__":
    t0 = 0.0
    y0 = 1.0
    t_fin = 1.0
    h = 0.2
    
    t_valores, y_euler = metodo_euler(f, t0, y0, t_fin, h)
    y_exacta = solucion_exacta(t_valores)
    error_abs = np.abs(y_exacta - y_euler)

    print(f"{'t':>6} | {'Euler':>10} | {'Exacta':>10} | {'Error Abs.':>10}")
    print("-" * 45)
    for t, ye, yex, err in zip(t_valores, y_euler, y_exacta, error_abs):
        print(f"{t:6.1f} | {ye:10.4f} | {yex:10.4f} | {err:10.4f}")

    # Gráfica comparativa
    plt.figure(figsize=(8, 5))
    plt.plot(t_valores, y_euler, "bo-", label="Aproximacion Euler (h = 0.2)")
    plt.plot(t_valores, y_exacta, "r--", linewidth=2, label="Solucion exacta: $y(t) = e^{2t}$")
    plt.title("Comparacion: Metodo de Euler vs. Solucion Exacta")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.grid(True, linestyle=":", alpha=0.7)
    plt.legend()
    plt.tight_layout()
    plt.savefig("comparacion_euler.png", dpi=150)
    plt.show()