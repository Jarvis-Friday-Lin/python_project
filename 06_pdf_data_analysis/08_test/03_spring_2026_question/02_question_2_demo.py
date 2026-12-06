print("========== Q2(a) ==========")
total = 0
for i in range(1, 6):
    if i % 2 == 0: total += i
    else: total -= i
    print(i, total)
assert total == -3
def branch_loop(nums):
    total = 0
    for x in nums:
        if x < 0: total += 1
        elif x % 2 == 0: total += 2
        else: total += 3
        print(total)
    return total
print("========== Q2(b) ==========")
assert branch_loop([3, -2, 4, 7]) == 9
