class Solution:
    def isHappy(self, n: int) -> bool:
        existed = set()

        while True:
            if n == 1: return True

            square_sum = 0
            str_n = str(n)

            for digit in str_n:
                square_sum += int(digit) ** 2

            n = square_sum

            if n in existed:
                return False

            else:
                existed.add(n)