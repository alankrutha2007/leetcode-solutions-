class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        for i in range(len(matrix)):
            min_element = matrix[i][0]
            col = 0
            for j in range(len(matrix[0])):
                if matrix[i][j] < min_element:
                    min_element = matrix[i][j]
                    col = j
            max_element = matrix[0][col]
            for k in range(len(matrix)):
                if matrix[k][col] > max_element:
                    max_element = matrix[k][col]
            if min_element == max_element:
                ans.append(min_element)
        return ans
