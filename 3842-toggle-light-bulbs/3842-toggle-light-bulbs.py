class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen =set()
        for i in bulbs:
            seen ^= {i}
        return sorted(seen)

        