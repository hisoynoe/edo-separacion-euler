# edo-separacion-euler

# Comparacion de la Solucion Analitica y el Metodo de Euler

La resolución analitica y numerica de una EDO separable de primer orden en Python

# 1. Descripcion

Se analiza el modelo de crecimiento exponencial definido por la siguiente ecuación diferencial y condición inicial:

dy/dt = 2y, con condicion inicial y(0) = 1

El objetivo es comparar la solucion exacta con la aproximacion numerica obtenida mediante el **Metodo de Euler** en el intervalo t en [0, 1] utilizando un tamaño de paso h = 0.2

# 2. Requisitos

Instala las dependencias necesarias:
```bash
pip install numpy matplotlib
