class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize: return False
        hand.sort()
        cnts = Counter(hand)
        for i in range(len(hand)):
            if cnts[hand[i]]:
                for j in range(hand[i], hand[i] + groupSize):
                    if not cnts[j]:
                        return False
                    cnts[j] -= 1
        return True

