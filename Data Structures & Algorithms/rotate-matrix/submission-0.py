class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        print(matrix)
        matrix.reverse()
        cols = len(matrix)

        for i in range(cols):
            for j in range(i + 1, cols):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        print(matrix)