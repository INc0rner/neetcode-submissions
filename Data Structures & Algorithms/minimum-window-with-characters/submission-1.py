from collections import deque
# import bisect

# def BBS(arr, target):
#     # Locate the leftmost insertion point
#     index = bisect.bisect_left(arr, target)
    
#     # Check if the element exists at that index
#     if index < len(arr) and arr[index] == target:
#         return index
#     return -1


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # hs_total == 0 record the index
        # hs_index note all t's index
        # index note all index (manage the left pointer)
        hs_index = {}
        hs_total = {}
        total = len(t)
        index = deque()
        ans = [0,10005]

        for c in set(t):
            hs_index[c] = deque()
        for c in t:
            if c in hs_total:  
                hs_total[c] += 1
            else:
                hs_total[c] = 1

        for i in range(len(s)):
            # print(s[i])
            # print(hs_index)
            # print(hs_total)
            # print(index)
            if s[i] in t:
                index.append(i)
                if total > 0 and hs_total[s[i]] > 0:
                    hs_index[s[i]].append(i)
                    hs_total[s[i]] -= 1
                    total -= 1
                    # print("flag1")
                else:
                    hs_index[s[i]].append(i)
                    index.remove(hs_index[s[i]].popleft())
                    # print("flag2")

                # elif hs_index[s[i]][0] == index[0]:
                #     hs_index[s[i]].append(i)
                #     hs_index[s[i]].popleft()
                #     index.popleft()
                #     print("flag2")

            if len(index) >  0 and (ans[1] - ans[0]) > (index[-1] - index[0]) and total == 0:
                ans[0] = index[0]
                ans[1] = index[-1]
        return s[ans[0]:ans[1]+1] if total == 0 else ""
                    
                