# 答题主体只调用print，不使用len/range/sum/max。
assignment_scores = [85, 58, 72, 60]
print("=== Q2(a) ===")
for score in assignment_scores:
    print(f"Score: {score}", 'Qualified' if score >= 60 else 'Unqualified')
print("=== Q2(b) ===")
unqualified_count = 0
for score in assignment_scores:
    if score < 60:
        unqualified_count += 1
print(f"Number of unqualified students: {unqualified_count}")
print("=== Q2(c) ===")
total, i = 0, 0
while i < 4:
    total += assignment_scores[i]
    i += 1
print(f"Total assignment score: {total}")
print("=== Q2(d) ===")
highest = assignment_scores[0]
for score in assignment_scores:
    if score > highest:
        highest = score
print(f"Highest assignment score: {highest}")
