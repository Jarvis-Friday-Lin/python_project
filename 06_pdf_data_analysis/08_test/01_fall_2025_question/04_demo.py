def secret(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y

def secret2(x, y):
    x = x * y
    y = x // y
    x = x // y
    return x, y

def secret3(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y

def is_list(element):
    return type(element) == list

def sum_even_nested(data):
    total = 0
    for element in data:
        if is_list(element):
            total += sum_even_nested(element)
        elif element % 2 == 0:
            total += element
    return total

def main():
    print("=== Q4(a)(i) ===")
    for x,y in [(101,-101),(0,55),(-73,-37),(30624700,30624770)]:
        print(secret(x,y))
    print("=== Q4(a)(ii) ===")
    for x,y in [(101,-101),(0,55),(-73,-37),(30624700,30624770),(5,0)]:
        try:
            print((x,y),secret2(x,y))
        except ZeroDivisionError as error:
            print((x,y),type(error).__name__,error)
    print("=== Q4(a)(iii) ===")
    print(secret3(0.1,0.2))
    print("=== Q4(b) ===")
    for data in [[1,2,[3,4,[5]],6],[10,[20,30],[[40],50]],[1,3,[5,7]],[]]:
        print(f"The sum of even numbers in {data} is: {sum_even_nested(data)}")

if __name__ == "__main__":
    main()
