import math
import os


class Figure:
    def dimension(self): return 2
    def perimetr(self): return 0.0
    def squareSurface(self): return 0.0
    def squareBase(self): return 0.0
    def height(self): return 0.0
    def volume(self): raise NotImplementedError


class Triangle(Figure):
    def __init__(self, a, b, c): 
        self.a, self.b, self.c = a, b, c

    def dimension(self): return 2

    def perimetr(self): return self.a + self.b + self.c

    def squareSurface(self):
        p = self.perimetr() / 2
        val = p * (p - self.a) * (p - self.b) * (p - self.c)
        return math.sqrt(max(0.0, val))

    def squareBase(self): return self.squareSurface()
    def height(self): return 0.0
    def volume(self): return self.squareSurface()


class Rectangle(Figure):
    def __init__(self, a, b): 
        self.a, self.b = a, b

    def dimension(self): return 2
    def perimetr(self): return 2 * (self.a + self.b)
    def squareSurface(self): return self.a * self.b
    def squareBase(self): return self.squareSurface()
    def height(self): return 0.0
    def volume(self): return self.squareSurface()


class Trapeze(Figure):
    def __init__(self, a, b, c, d): 
        self.a, self.b, self.c, self.d = a, b, c, d

    def dimension(self): return 2
    def perimetr(self): return self.a + self.b + self.c + self.d

    def squareSurface(self):
        diff = abs(self.b - self.a)
        if diff < 1e-9: return 0.0
        if not (diff + self.c > self.d and diff + self.d > self.c and self.c + self.d > diff): 
            return 0.0
        h_sq = self.c ** 2 - (((diff ** 2 + self.c ** 2 - self.d ** 2) / (2 * diff)) ** 2)
        return ((self.a + self.b) / 2) * math.sqrt(max(0.0, h_sq))

    def squareBase(self): return self.squareSurface()
    def height(self):
        diff = abs(self.b - self.a)
        if diff < 1e-9: return 0.0
        h_sq = self.c ** 2 - (((diff ** 2 + self.c ** 2 - self.d ** 2) / (2 * diff)) ** 2)
        return math.sqrt(max(0.0, h_sq))

    def volume(self): return self.squareSurface()


class Parallelogram(Figure):
    def __init__(self, a, b, h): 
        self.a, self.b, self.h = a, b, h

    def dimension(self): return 2
    def perimetr(self): return 2 * (self.a + self.b)
    def squareSurface(self): return self.a * self.h
    def squareBase(self): return self.squareSurface()
    def height(self): return self.h
    def volume(self): return self.squareSurface()


class Circle(Figure):
    def __init__(self, r): 
        self.r = r

    def dimension(self): return 2
    def perimetr(self): return 2 * math.pi * self.r
    def squareSurface(self): return math.pi * (self.r ** 2)
    def squareBase(self): return self.squareSurface()
    def height(self): return 0.0
    def volume(self): return self.squareSurface()


class Ball(Figure):
    def __init__(self, r): 
        self.r = r

    def dimension(self): return 3
    def perimetr(self): return 0.0
    def squareSurface(self): return 4 * math.pi * (self.r ** 2)
    def squareBase(self): return 0.0
    def height(self): return 2 * self.r
    def volume(self): return (4 / 3) * math.pi * (self.r ** 3)


class TriangularPyramid(Triangle):
    def __init__(self, side, h):
        super().__init__(side, side, side)
        self.h_val = h

    def dimension(self): return 3
    def perimetr(self): return 0.0
    def squareSurface(self):
        base_s = super().squareSurface()
        r_incircle = base_s / (super().perimetr() / 2) if super().perimetr() > 0 else 0
        sh = math.sqrt(self.h_val**2 + r_incircle**2)
        side_s = 0.5 * super().perimetr() * sh
        return base_s + side_s

    def squareBase(self): return super().squareSurface()
    def height(self): return self.h_val
    def volume(self): return (1 / 3) * super().squareSurface() * self.h_val


class QuadrangularPyramid(Rectangle):
    def __init__(self, a, b, h):
        super().__init__(a, b)
        self.h_val = h

    def dimension(self): return 3
    def perimetr(self): return 0.0
    def squareBase(self): return super().squareSurface()
    def height(self): return self.h_val
    def volume(self): return (1 / 3) * super().squareSurface() * self.h_val


class RectangularParallelepiped(Rectangle):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c

    def dimension(self): return 3
    def perimetr(self): return 0.0
    def squareSurface(self): return 2 * (self.a * self.b + self.b * self.c + self.a * self.c)
    def squareBase(self): return super().squareSurface()
    def height(self): return self.c
    def volume(self): return self.a * self.b * self.c


class Cone(Circle):
    def __init__(self, r, h):
        super().__init__(r)
        self.h_val = h

    def dimension(self): return 3
    def perimetr(self): return 0.0
    def squareSurface(self):
        base_s = super().squareSurface()
        l_side = math.sqrt(self.r**2 + self.h_val**2)
        side_s = math.pi * self.r * l_side
        return base_s + side_s

    def squareBase(self): return super().squareSurface()
    def height(self): return self.h_val
    def volume(self): return (1 / 3) * super().squareSurface() * self.h_val


class TriangularPrism(Triangle):
    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self.h_val = h

    def dimension(self): return 3
    def perimetr(self): return 0.0
    def squareSurface(self): return 2 * super().squareSurface() + super().perimetr() * self.h_val
    def squareBase(self): return super().squareSurface()
    def height(self): return self.h_val
    def volume(self): return super().squareSurface() * self.h_val


def parse_file(full_path):
    if not os.path.exists(full_path):
        return []

    classes = {
        "Triangle": Triangle, "Rectangle": Rectangle, "Trapeze": Trapeze,
        "Parallelogram": Parallelogram, "Circle": Circle, "Ball": Ball,
        "TriangularPyramid": TriangularPyramid, "QuadrangularPyramid": QuadrangularPyramid,
        "RectangularParallelepiped": RectangularParallelepiped, "Cone": Cone,
        "TriangularPrism": TriangularPrism
    }

    shapes = []
    with open(full_path, 'r', encoding='utf-8') as f:
        for idx, line in enumerate(f, 1):
            parts = line.split()
            if not parts: continue
            name, params = parts[0], list(map(float, parts[1:]))
            if name in classes:
                try:
                    fig = classes[name](*params)
                    shapes.append((name, fig))
                except (ValueError, TypeError) as e:
                    print(f"Помилка даних у файлі {os.path.basename(full_path)} рядок {idx}: {e}")
    return shapes


if __name__ == "__main__":
    file_names = ["input01.txt", "input02.txt", "input03.txt"]
    global_shapes = []
    file_results = {}

    for name in file_names:
        file_shapes = parse_file(name)
        if file_shapes:
            global_shapes.extend(file_shapes)
            max_pair = max(file_shapes, key=lambda item: item[1].volume())
            file_results[name] = (max_pair[0], max_pair[1].volume())
        else:
            file_results[name] = ("Невідомо", -1)

    print(f"{'Файл':<15} | {'Найбільша фігура':<25} | {'Міра (V/S)':<15}")
    print("-" * 65)
    for name in file_names:
        fig_name, value = file_results[name]
        if value != -1:
            print(f"{name:<15} | {fig_name:<25} | {value:.2f}")
        else:
            print(f"{name:<15} | {'Порожній/Відсутній':<25} | {'-':<15}")

    print("\n" + "=" * 65)
    if global_shapes:
        global_max_pair = max(global_shapes, key=lambda item: item[1].volume())
        print(f"ГЛОБАЛЬНИЙ МАКСИМУМ СЕРЕД УСІХ ФІГУР:")
        print(f"Тип фігури: {global_max_pair[0]}")
        print(f"Максимальне значення (V/S): {global_max_pair[1].volume():.4f}")
    else:
        print("Не знайдено жодної фігури для глобального порівняння.")
