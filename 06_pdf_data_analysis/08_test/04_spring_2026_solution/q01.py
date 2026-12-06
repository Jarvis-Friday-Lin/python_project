"""Q1：保留原错误代码的语义，用异常捕获保证演示可继续。"""
import numpy as np
import pandas as pd

def main():
    cases = [
        ('a', 'def check():\n print("checked")\n return True\nx=5\nif x>0 or check(): print("done")'),
        ('b', 'lst=[[1,2],3,4]\ncopy=lst[:]\ncopy[0][1]=99\nprint(lst)'),
        ('c', 'def has_duplicates(data):\n seen=[]\n for item in data:\n  if item in seen: return True\n  seen.append(item)\n return False\nprint(has_duplicates([1,2,2,3]))'),
        ('d', 'balance=100\ndef withdraw(amount):\n balance=balance-amount\nwithdraw(20)\nprint(balance)'),
        ('e', 'x=5\ndef modify():\n global x\n x=10\n print(x)\nmodify()\nprint(x)'),
        ('f', 'my_tuple=(1,2,[3,4])\nmy_tuple[2].append(5)\nprint(my_tuple)'),
        ('g', 'def count_down(n):\n if n<=0: return 0\n return n+count_down(n-2)\nprint(count_down(7))'),
        ('h', 'arr=np.arange(36).reshape(4,-1,-1)\nprint(arr.shape)'),
        ('i', 'class Rect:\n def __init__(*args):\n  self.x=float(args[1])\n  self.y=float(args[2])\n def area(self): return self.x*self.y\n def area_scaled(self,scale): return self.x*self.y*scale\nr=Rect(5,10.2)\nprint(r.area())\nprint(r.area_scaled(2.5))'),
        ('j', 's=pd.Series([10,20,30],index=["a","b","c"])\nprint(s.loc["a":"b"])\nprint(s.iloc[0:2])\nassert s.loc["a":"b"].equals(s.iloc[0:2])'),
    ]
    expected = {'d': UnboundLocalError, 'h': ValueError, 'i': NameError}
    for part, code in cases:
        print('\n'+'='*16+' Q1('+part+') '+'='*16)
        try:
            # 独立命名空间防止上一小题的变量掩盖原题中的 NameError。
            exec(code, {'np': np, 'pd': pd})
            assert part not in expected
        except (UnboundLocalError, ValueError, NameError) as exc:
            assert part in expected and isinstance(exc, expected[part])
            print('预期异常：', type(exc).__name__, str(exc))
    print('\n'+'='*16+' 官方判断 '+'='*16)
    print('F T T F T F T F T T')

if __name__ == '__main__':
    main()
