import random
x1 = random.randint(0,10)
y1 = random.randint(0,10)
h1 = random.randint(0,10)
w1 = random.randint(0,10)
def Rectangle(x,y,h,w):
    T2 = (x+w,y)
    T3 = (x+w,y+h)
    T4 = (x,y+h)
    return T2,T3,T4
T2,T3,T4=Rectangle(x1,y1,h1,w1)
print(f'Высота прямоугольника {h1}, ширина {w1}')
print(f'Координата первой точки прямоугольника: {x1,y1}')
print(f'Координата второй точки прямоугольника: {T2}')
print(f'Координата третьей точки прямоугольника: {T3}')
print(f'Координата четвертой точки прямоугольника: {T4}')