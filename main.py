from abc import ABC, abstractmethod

# Shape interface
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

# Circle class
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius

# Rectangle class
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# Factory class
class ShapeFactory:
    @staticmethod
    def create_shape(shape_type, **kwargs):
        if shape_type == 'circle':
            return Circle(kwargs['radius'])
        elif shape_type == 'rectangle':
            return Rectangle(kwargs['width'], kwargs['height'])
        else:
            raise ValueError('Invalid shape type')

# Example usage
factory = ShapeFactory()
circle = factory.create_shape('circle', radius=5)
rectangle = factory.create_shape('rectangle', width=4, height=6)

print(f'Circle area: {circle.area()}')
print(f'Circle perimeter: {circle.perimeter()}')
print(f'Rectangle area: {rectangle.area()}')
print(f'Rectangle perimeter: {rectangle.perimeter()}')
```

Kodda quyidagilar mavjud:

1. `Shape` interface: bu interfeysda `area` va `perimeter` metodlari mavjud, ular har bir shakl uchun implementatsiyani talab qiladi.
2. `Circle` va `Rectangle` klasslari: bu klasslar `Shape` interfeysni implementatsiya qiladi va shaklning xususiyatlari bo'yicha metodlarni implementatsiya qiladi.
3. `ShapeFactory` klassi: bu klassda `create_shape` metod mavjud, u shakl turi va uning xususiyatlari bo'yicha obyekt yaratadi.
4. Misol foydalanish: `ShapeFactory` klassidan obyekt yaratib, shakl turi va uning xususiyatlari bo'yicha obyekt yaratadi va uning xususiyatlari bo'yicha metodlarni chaqiradi.
