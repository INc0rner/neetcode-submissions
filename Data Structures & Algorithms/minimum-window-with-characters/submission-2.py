from collections import deque

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        
        # 1. 腳踏實地統計 t 的需求總量與個別字元數量
        hs_total = {}
        for c in t:
            hs_total[c] = hs_total.get(c, 0) + 1
            
        # 2. 僅保留個別字元的索引佇列 (hs_index)，徹底拿掉全域的 index deque
        hs_index = {c: deque() for c in hs_total}
        
        total = len(t)
        ans = [0, float('inf')] # 用無限大當初始右邊界，比 10005 更安全

        for i in range(len(s)):
            char = s[i]
            
            if char in hs_total:
                # 如果該字元收集的數量還沒達標，代表這是一個「有效補給」
                if len(hs_index[char]) < hs_total[char]:
                    total -= 1
                else:
                    # 如果已經達標了，直接從它自己的佇列前端 popleft()
                    # 這是鍊結串列的頭端操作，完美的 O(1)！直接取代了原本的 remove()
                    hs_index[char].popleft()
                
                # 將新索引加入該字元的專屬佇列
                hs_index[char].append(i)

                # 3. 當所有字元都集齊時 (total == 0)，尋找目前窗口的左邊界
                if total == 0:
                    # 這裡就是你的天才之處：左邊界一定是所有特定字元佇列中最前端（最舊）的那個索引！
                    # 因為 t 的獨特字元種類最多只有 52 種（大小寫），這裡的 min() 最多只比對 52 次
                    # 52 是一個固定的常數，因此這個操作是 O(52) = O(1)
                    current_left = min(deq[0] for deq in hs_index.values())
                    
                    # 看看有沒有打破最短紀錄
                    if (i - current_left) < (ans[1] - ans[0]):
                        ans[0] = current_left
                        ans[1] = i
                        
        return s[ans[0]:ans[1]+1] if ans[1] != float('inf') else ""