class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result = [[1]]

        for n in range(2, numRows + 1):
            row = []

            row.append(1)

            for cell in range(1, n - 1):
                row.append(result[-1][cell] + result[-1][cell - 1])

            row.append(1)

            result.append(row)

        return result