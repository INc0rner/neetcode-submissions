class Solution:
    def dailyTemperatures(self, ts: List[int]) -> List[int]:
        rev = []
        mono = []
        for i in range(-1,-(len(ts)+1),-1):
            # print(mono,rev,i,ts[i])
            # print()
            if rev :
                while (mono and ts[i] >= ts[mono[-1]]):
                    mono.pop()
                if mono:
                    rev.append(abs(i-mono[-1]))
                else:
                    rev.append(0)
                mono.append(i)
            else:
                rev.append(0)
                mono.append(i)
        return rev[::-1]