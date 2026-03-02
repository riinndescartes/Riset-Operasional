import numpy as np
from scipy.optimize import linear_sum_assignment

# Tabel pekerjaan dan karyawan
cost_matrix = np.array([
    [2, 8, 7],
    [8, 9, 5],
    [7, 11, 12]
])

# Mencari nilai maksimum dari matriks biaya
max_value = np.max(cost_matrix)

# Mengubah matriks biaya menjadi matriks keuntungan
profit_matrix = max_value - cost_matrix

# Menerapkan Hungarian Algorithm pada matriks keuntungan
row_ind, col_ind = linear_sum_assignment(profit_matrix)

# Mencetak hasil penugasan optimal
print("Penugasan Optimal:")
for i in range(len(row_ind)):
    print(f"Karyawan {row_ind[i]} akan mengerjakan Pekerjaan {col_ind[i]}")

# Menghitung keuntungan maksimum (biaya minimum)
max_profit = max_value * len(row_ind) - profit_matrix[row_ind, col_ind].sum()
print(f"\nKeuntungan Maksimum: {max_profit}")
