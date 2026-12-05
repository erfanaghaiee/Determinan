# محاسبه دترمینان ماتریس به روش بسط لاپلاس


def get_minor(matrix, row, col):
    """
    Create a submatrix by removing the specified row and column.
    """
    return [
        [matrix[i][j] for j in range(len(matrix)) if j != col]
        for i in range(len(matrix))
        if i != row
    ]


def determinant(matrix):
    """
    Calculate the determinant using Laplace Expansion.
    """

    # Validate that the matrix is square
    n = len(matrix)

    if n == 0:
        raise ValueError("Matrix cannot be empty.")

    if any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square.")

    # Base case: 1x1 matrix
    if n == 1:
        return matrix[0][0]

    # Base case: 2x2 matrix
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    # Recursive Laplace Expansion along the first row
    det = 0

    for j in range(n):
        sign = (-1) ** j
        minor = get_minor(matrix, 0, j)

        det += sign * matrix[0][j] * determinant(minor)

    return det


# Example
matrix = [[1, 2, 3], [0, 4, 5], [1, 0, 6]]

result = determinant(matrix)

print("Matrix:")
for row in matrix:
    print(row)

print("Determinant:", result)
