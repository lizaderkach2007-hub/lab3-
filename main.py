import math
import os




class Figure:
    def volume(self): raise NotImplementedError


class Triangle(Figure):
    def __init__(self, a, b, c): self.a, self.b, self.c = a, b, c

    def square(self):
        p = (self.a + self.b + self.c) / 2
        val = p * (p - self.a) * (p - self.b) * (p - self.c)
        return math.sqrt(max(0, val))

    def volume(self): return self.square()


class Rectangle(Figure):
    def __init__(self, a, b): self.a, self.b = a, b

    def square(self): return self.a * self.b

    def volume(self): return self.square()


class Trapeze(Figure):
    def __init__(self, a, b, c, d): self.a, self.b, self.c, self.d = a, b, c, d

    def square(self):
        if abs(self.a - self.b) < 1e-9: return 0
        h_sq = self.c ** 2 - (((self.b - self.a) ** 2 + self.c ** 2 - self.d ** 2) / (2 * (self.b - self.a))) ** 2
        return ((self.a + self.b) / 2) * math.sqrt(max(0, h_sq))

    def volume(self): return self.square()


class Parallelogram(Figure):
    def __init__(self, a, b, h): self.a, self.b, self.h = a, b, h

    def square(self): return self.a * self.h

    def volume(self): return self.square()


class Circle(Figure):
    def __init__(self, r): self.r = r

    def square(self): return math.pi * (self.r ** 2)

    def volume(self): return self.square()


class Ball(Figure):
    def __init__(self, r): self.r = r

    def volume(self): return (4 / 3) * math.pi * (self.r ** 3)


class TriangularPyramid(Triangle):
    def __init__(self, side, h):
        super().__init__(side, side, side)
        self.h = h

    def volume(self): return (1 / 3) * super().square() * self.h


class QuadrangularPyramid(Rectangle):
    def __init__(self, a, b, h):
        super().__init__(a, b)
        self.h = h

    def volume(self): return (1 / 3) * super().square() * self.h


class RectangularParallelepiped(Rectangle):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c

    def volume(self): return self.a * self.b * self.c


class Cone(Circle):
    def __init__(self, r, h):
        super().__init__(r)
        self.h = h

    def volume(self): return (1 / 3) * super().square() * self.h


class TriangularPrism(Triangle):
    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self.h = h

    def volume(self): return super().square() * self.h




def analyze_file(full_path):
    if not os.path.exists(full_path):
        print(f"Помилка: Файл не знайдено за шляхом: {full_path}")
        return None

    max_val = -1
    max_fig = "Невідомо"

    classes = {
        "Triangle": Triangle, "Rectangle": Rectangle, "Trapeze": Trapeze,
        "Parallelogram": Parallelogram, "Circle": Circle, "Ball": Ball,
        "TriangularPyramid": TriangularPyramid, "QuadrangularPyramid": QuadrangularPyramid,
        "RectangularParallelepiped": RectangularParallelepiped, "Cone": Cone,
        "TriangularPrism": TriangularPrism
    }

    with open(full_path, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.split()
            if not parts: continue
            name, params = parts[0], list(map(float, parts[1:]))
            try:
                if name in classes:
                    fig = classes[name](*params)
                    v = fig.volume()
                    if v > max_val:
                        max_val, max_fig = v, name
            except:
                continue
    return max_fig, max_val



if __name__ == "__main__":
    base_path = r"C:\Users\lizad\OneDrive\Рабочий стол\ооп\lab_3"

    file_names = ["input01.txt", "input02.txt", "input03.txt"]

    print(f"{'Файл':<15} | {'Найбільша фігура':<25} | {'Міра (V/S)':<15}")
    print("-" * 65)

    for name in file_names:

        full_path = os.path.join(base_path, name)
        result = analyze_file(full_path)

        if result:
            fig_name, value = result
            print(f"{name:<15} | {fig_name:<25} | {value:.2f}")