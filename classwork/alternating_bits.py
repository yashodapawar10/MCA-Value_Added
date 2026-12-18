#lc 693-Binary numbers with alternating bits
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        x=n^(n>>1)
        return (x&(x+1))==0