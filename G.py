n = int(input())

def calc_leftover(r, a, b, x, y):
    ta = 0
    chunks = r // (x + y)
    ta += chunks * x * a
    r-=chunks*(x + y)
    if r == 0:
        return ta
    if r <= y:
        return ta + (r * b)
    afresh = (r-y) * a
    if afresh <= r * b:
        return ta + r * b
    return ta + afresh
    



def solve():
    score = 0
    n, a, b, x, y = map(int, input().split())
    if n <= x:
        return n * a
    if a == b:
        return n * b
    score+=x * a
    n-=x
    tired = n * b
    afresh = calc_leftover(n, a, b, x, y)
    if afresh > tired:
        return score + afresh
    return score + tired

for i in range(n):
    print(solve())




    
