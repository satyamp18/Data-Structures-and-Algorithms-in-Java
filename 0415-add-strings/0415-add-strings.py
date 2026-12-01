class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        result: list[str] = []
        zero_ascii = ord("0")

        while i >= 0 or j >= 0 or carry:
            d1 = ord(num1[i]) - zero_ascii if i >= 0 else 0
            d2 = ord(num2[j]) - zero_ascii if j >= 0 else 0

            total = d1 + d2 + carry
            result.append(str(total % 10))
            carry = total // 10

            i -= 1
            j -= 1

        return "".join(reversed(result))