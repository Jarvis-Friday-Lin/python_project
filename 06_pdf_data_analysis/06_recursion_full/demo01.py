def handshake(n: int) -> int:
    if n <= 1: # Base case
        return 0 # No one to shake hands

    a = handshake(n - 1)
    print(a)
    return a + (n - 1)# General case


print(handshake(5))

