class Solution:
    def canAliceWin(self, n: int) -> bool:
        stones_to_remove = 10
        alice_turn = True

        while n >= stones_to_remove:
            n -= stones_to_remove
            stones_to_remove -= 1
            alice_turn = not alice_turn

        # The loop ends when the current player (`alice_turn`) cannot make a move,
        # meaning that player loses and the other player wins.
        return not alice_turn