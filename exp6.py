import sys

def matrixChainOrder(p):

    n = len(p)

    m = [[0 for _ in range(n)] for _ in range(n)]

    for L in range(2, n):

        for i in range(1, n - L + 1):

            j = i + L - 1

            m[i][j] = sys.maxsize

            for k in range(i, j):

                cost = (m[i][k] +
                        m[k + 1][j] +
                        p[i - 1] * p[k] * p[j])

                if cost < m[i][j]:
                    m[i][j] = cost

    return m[1][n - 1]


# ------------ Driver Code ------------

p = [15, 35, 25, 40, 12]

print("Matrix Dimensions :", p)

minimumCost = matrixChainOrder(p)

print("Minimum Number of Multiplications :", minimumCost)