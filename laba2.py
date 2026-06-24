def det3(m):
    return (m[0][0] * m[1][1] * m[2][2] + m[0][1] * m[1][2] * m[2][0] + m[0][2] * m[1][0] * m[2][1] -
            m[0][2] * m[1][1] * m[2][0] - m[0][1] * m[1][0] * m[2][2] - m[0][0] * m[1][2] * m[2][1])
def cramer(A, B):
    d = det3(A)
    A1 = [row[:] for row in A]
    A2 = [row[:] for row in A]
    A3 = [row[:] for row in A]
    for i in range(3):
        A1[i][0] = B[i]
        A2[i][1] = B[i]
        A3[i][2] = B[i]
    x = det3(A1) / d
    y = det3(A2) / d
    z = det3(A3) / d
    return x, y, z
matrix_A = [
    [2, 1, 1],
    [1, -1, 0],
    [3, -1, 2]
]
vector_B = [2, -2, 2]
res_x, res_y, res_z = cramer(matrix_A, vector_B)
print(f"x1 = {res_x:.4f}")
print(f"x2 = {res_y:.4f}")
print(f"x3 = {res_z:.4f}")