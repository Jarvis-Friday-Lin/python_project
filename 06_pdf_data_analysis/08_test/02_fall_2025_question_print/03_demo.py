def process_data(score_list, student_id, student_dict):
    adjusted_scores = [score * 1.1 for score in score_list if score > 85]
    # get第二参数是键不存在时的返回值。
    student_name = student_dict.get(student_id, "Unknown Student")
    return adjusted_scores, student_name

def count_scores():
    student_tuple = (202501, "Alice", [58, 90, 75])
    pass_count = 0
    for i in range(len(student_tuple[2])):
        if student_tuple[2][i] >= 60:
            pass_count += 1
    student_tuple = (student_tuple[0], "Alice Smith", student_tuple[2])
    score_dict = {202501: student_tuple[2]}
    score_dict[202501].append(88)
    print("pass_count:", pass_count)
    print("student_tuple:", student_tuple)
    print("score_dict:", score_dict)

def main():
    print("=== Q3(a)(i) ===")
    data = [10,20,30,40,50,60,70,80]
    print(f"Subset: {data[1:7:2]}")
    val = data.pop(-2)
    print(f"Popped: {val}")
    print(f"Final Data: {data[-3:]}")
    print("=== Q3(a)(ii) ===")
    locations, home_coords = {}, [22,114]
    try:
        locations[home_coords] = "Home"
    except TypeError as error:
        print(type(error).__name__, error)
    home_coords = (22,114)
    locations[home_coords] = "Home"
    print(locations)
    print("=== Q3(b)(i) ===")
    score_list = [92.5,88.0,76.5,95.0,82.0]
    info_tuple = ("Alice",202501,score_list,"Math")
    student_dict = {202501:"Alice",202502:"Bob",202503:"Charlie"}
    print(score_list[1:4:2])
    info_tuple[2][0] = 90.0
    print(info_tuple[2][0])
    print(202504 in student_dict)
    new_tuple = info_tuple[:2] + ("Physics",89.0)
    print(new_tuple[-1])
    print("=== Q3(b)(ii): 实际浮点输出 ===")
    result_scores,name = process_data([80,92,78,88,95],202504,{202501:"Alice",202502:"Bob"})
    print(result_scores)
    print(name)
    print("=== Q3(b)(iii) ===")
    count_scores()

if __name__ == "__main__":
    main()
