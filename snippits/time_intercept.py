delta = 26.5 * 60
speed = 1.25

c = 0.0
p = 0.0 - delta

i = 1
while not (p >= c):
    print(i, c, p)
    i = i+1
    c = c+1
    p = p+speed
    
print((i // 60) // 60, (i // 60) % 60, i % 60)