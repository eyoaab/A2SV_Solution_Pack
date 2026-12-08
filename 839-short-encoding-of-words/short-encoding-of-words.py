class Solution:
    def minimumLengthEncoding(self, A: List[str]) -> int:

        store = set()
        ans = 0

        A.sort(key=lambda x:-len(x))

        for e in A:
            if e in store:
                continue
            ans += len(e) + 1
            while len(e) > 0:
                store.add(e)
                e = e[1:]
        
        return ans