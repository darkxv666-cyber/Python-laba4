import numpy as np

# ---------- 1. УМНОЖЕНИЕ МАТРИЦ ----------

print("\n1. Умножение матриц A(3x5) * B(5x2)")

A = np.random.randint(1,10,(3,5))
B = np.random.randint(1,10,(5,2))

C = A @ B

print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)

print("\nResult A*B:")
print(C)


# ---------- 2. МАТРИЦА * ВЕКТОР ----------

print("\n2. Умножение матрицы (5x3) на вектор")

A = np.random.randint(1,10,(5,3))
v = np.random.randint(1,10,3)

result = A @ v

print("Matrix:")
print(A)

print("\nVector:")
print(v)

print("\nResult:")
print(result)


# ---------- 3. РЕШЕНИЕ СЛАУ ----------

print("\n3. Решение системы линейных уравнений")

A = np.array([[3,2],
              [1,2]])

b = np.array([5,5])

x = np.linalg.solve(A,b)

print("Solution:")
print(x)


# ---------- 4. ОПРЕДЕЛИТЕЛЬ ----------

print("\n4. Определитель матрицы")

M = np.random.randint(1,10,(5,5))

det = np.linalg.det(M)

print("Matrix:")
print(M)

print("\nDeterminant:")
print(det)


# ---------- 5. ОБРАТНАЯ И ТРАНСПОНИРОВАННАЯ ----------

print("\n5. Обратная и транспонированная матрица")

inverse = np.linalg.inv(M)
transpose = M.T

print("\nInverse:")
print(inverse)

print("\nTranspose:")
print(transpose)


# ---------- 6. ПРОВЕРКА СОБСТВЕННЫХ ЗНАЧЕНИЙ ----------

print("\n6. Проверка det(A) = произведение собственных значений")

eigenvalues = np.linalg.eigvals(M)

product = np.prod(eigenvalues)

print("Eigenvalues:")
print(eigenvalues)

print("\nProduct of eigenvalues:")
print(product)

print("\nDeterminant:")
print(det)


input("\nНажмите Enter для выхода")