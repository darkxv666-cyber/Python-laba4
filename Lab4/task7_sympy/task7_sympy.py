import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# ---------- ОБЪЯВЛЯЕМ ПЕРЕМЕННУЮ ----------

x = sp.symbols('x')

# ---------- ВЫБИРАЕМ ФУНКЦИЮ ----------

f = sp.sin(x) * sp.exp(x)

print("\nФункция:")
print(f)

# ---------- ПРОИЗВОДНАЯ ----------

df = sp.diff(f, x)

print("\nПроизводная:")
print(df)

# ---------- ИНТЕГРАЛ ----------

integral = sp.integrate(f, x)

print("\nИнтеграл:")
print(integral)

# ---------- ГРАФИК ----------

print("\nСтроим график...")

f_num = sp.lambdify(x, f, "numpy")

xs = np.linspace(-5,5,200)
ys = f_num(xs)

plt.plot(xs,ys)
plt.title("f(x) = sin(x) * e^x")
plt.grid()
plt.show()


# ---------- НЕЛИНЕЙНОЕ УРАВНЕНИЕ ----------

print("\nРешение нелинейного уравнения")

eq = sp.sin(x) - x/2

solutions = sp.solve(eq,x)

print("Решения:")
print(solutions)


# ---------- СИСТЕМА НЕЛИНЕЙНЫХ УРАВНЕНИЙ ----------

print("\nРешение системы")

y = sp.symbols('y')

system = [
    x**2 + y - 2,
    x + y**2 - 2
]

sol = sp.solve(system,[x,y])

print("Решения системы:")
print(sol)

input("\nНажмите Enter для выхода")