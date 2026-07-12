class Solution:
    def evalRPN(self, ts: List[str]) -> int:
        op = ["+","-","/","*"]
        nums = []
        ans = 0
        flag = True # is it first time?

        for i in range(len(ts)):
            c = ts[i]
            if c in op:
                if c == "+":
                    a = nums.pop()
                    b = nums.pop()
                    nums.append(a+b)
                elif c == "-":
                    a = nums.pop()
                    b = nums.pop()
                    nums.append(b-a)
                elif c == "*":
                    a = nums.pop()
                    b = nums.pop()
                    nums.append(a*b)
                elif c == "/":
                    a = nums.pop()
                    b = nums.pop()
                    nums.append(int(b/a))
            else:
                nums.append(int(c))
        print(nums[0])
        return int(nums[0])