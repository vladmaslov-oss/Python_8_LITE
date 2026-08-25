import datetime  # не используется в коде, но оставлено на будущее

# ============================================================
# КЛАСС Product - описывает товар
# ============================================================
class Product:
    """Класс товара. Хранит название и цену."""
    
    def __init__(self, name, price):
        """
        Конструктор. Вызывается при создании нового товара.
        self - ссылка на сам создаваемый объект.
        name, price - параметры, которые мы передаём.
        """
        self.name = name    # сохраняем название внутрь объекта
        self.price = price  # сохраняем цену внутрь объекта

    def __str__(self):
        """
        Вызывается при print(товар). Возвращает красивую строку для пользователя.
        f"...{self.price:.2f}" - форматирование: 2 знака после запятой.
        """
        return f"{self.name} (${self.price:.2f})"

    def __repr__(self):
        """
        Вызывается в режиме отладки. Показывает, как был создан объект.
        """
        return f"Product('{self.name}', {self.price})"

    def __eq__(self, other):
        """
        Вызывается при сравнении ==.
        Проверяем, что other тоже Product, и сравниваем цены.
        """
        if not isinstance(other, Product):
            return NotImplemented  # если сравнивают с чем-то другим — не знаем, как сравнивать
        return self.price == other.price

    def __lt__(self, other):
        """
        Вызывается при сравнении <.
        """
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price


# ============================================================
# КЛАСС Discount - описывает скидку
# ============================================================
class Discount:
    """Класс для работы со скидками."""
    
    def __init__(self, description, discount_percent):
        self.description = description          # например, "Сезонная скидка"
        self.discount_percent = discount_percent # число от 0 до 100

    @staticmethod
    def apply_discount(price, percent):
        """
        СТАТИЧЕСКИЙ МЕТОД.
        Это просто функция, которая живёт внутри класса для удобства.
        Не требует self или cls.
        Рассчитывает цену после применения скидки.
        """
        if percent < 0 or percent > 100:
            raise ValueError("Процент скидки должен быть от 0 до 100")
        return price * (100 - percent) / 100

    @staticmethod
    def seasonal_discount(price):
        """Сезонная скидка 10%."""
        return Discount.apply_discount(price, 10)

    @staticmethod
    def promo_discount(price, code):
        """Скидка по промокоду: 20% для 'SAVE20', иначе без скидки."""
        if code == "SAVE20":
            return Discount.apply_discount(price, 20)
        return price


# ============================================================
# КЛАСС Order - описывает заказ
# ============================================================
class Order:
    """
    Класс заказа.
    _total_orders и _total_sum — КЛАССОВЫЕ переменные.
    Они общие для ВСЕХ заказов.
    """
    _total_orders = 0   # сколько всего заказов создано
    _total_sum = 0.0    # общая сумма всех заказов

    def __init__(self, products, discount=None):
        """
        products - список товаров (объектов Product).
        discount - объект Discount или None (если скидки нет).
        """
        self.products = products
        self.discount = discount

        # Считаем сумму без скидки: проходим по всем товарам и складываем их цены
        self.subtotal = sum(p.price for p in products)

        # Если есть скидка — применяем её
        if discount:
            self.total = Discount.apply_discount(self.subtotal, discount.discount_percent)
        else:
            self.total = self.subtotal

        # Обновляем классовую статистику (увеличиваем счётчики)
        Order._total_orders += 1
        Order._total_sum += self.total

    @classmethod
    def get_total_orders(cls):
        """
        МЕТОД КЛАССА.
        Возвращает общее количество заказов.
        cls — ссылка на сам класс Order.
        """
        return cls._total_orders

    @classmethod
    def get_total_sum(cls):
        """Возвращает общую сумму всех заказов."""
        return cls._total_sum

    def __str__(self):
        """Красивый вывод заказа для пользователя."""
        prod_str = ", ".join(str(p) for p in self.products)
        if self.discount:
            return f"Заказ: [{prod_str}], скидка {self.discount.description} ({self.discount.discount_percent}%), итого: ${self.total:.2f}"
        else:
            return f"Заказ: [{prod_str}], без скидки, итого: ${self.total:.2f}"

    def __repr__(self):
        """Отладочный вывод."""
        return f"Order({self.products}, discount={self.discount})"


# ============================================================
# КЛАСС Customer - описывает клиента
# ============================================================
class Customer:
    """Класс клиента."""
    
    def __init__(self, name):
        self.name = name
        self.orders = []   # список заказов (изначально пустой)

    def add_order(self, order):
        """Добавляет заказ клиенту."""
        self.orders.append(order)

    def __str__(self):
        """Красивый вывод клиента."""
        if self.orders:
            orders_info = ", ".join(str(o) for o in self.orders)
        else:
            orders_info = "нет заказов"
        return f"Клиент: {self.name}, Заказы: {orders_info}"

    def __repr__(self):
        return f"Customer('{self.name}')"


# ============================================================
# ДЕМОНСТРАЦИЯ РАБОТЫ
# ============================================================
if __name__ == "__main__":
    # 1. Создаём товары (экземпляры класса Product)
    p1 = Product("Ноутбук", 1200.00)
    p2 = Product("Мышь", 25.50)
    p3 = Product("Клавиатура", 45.00)
    p4 = Product("Монитор", 300.00)

    # 2. Создаём клиентов
    customer1 = Customer("Алексей")
    customer2 = Customer("Мария")

    # 3. Создаём скидки
    seasonal = Discount("Сезонная скидка", 10)     # 10%
    promo = Discount("Промокод SAVE20", 20)        # 20%

    # 4. Формируем заказы
    order1 = Order([p1, p2], seasonal)   # ноутбук + мышь, сезонная скидка
    order2 = Order([p3, p4], promo)      # клавиатура + монитор, промокод
    order3 = Order([p1, p4])             # ноутбук + монитор, без скидки
    order4 = Order([p2, p3, p4], Discount("Праздничная скидка", 15))  # 15%

    # 5. Добавляем заказы клиентам
    customer1.add_order(order1)
    customer1.add_order(order3)
    customer2.add_order(order2)
    customer2.add_order(order4)

    # 6. Вывод информации
    print("=== ИНФОРМАЦИЯ О КЛИЕНТАХ ===")
    print(customer1)
    print(customer2)

    print("\n=== ИНФОРМАЦИЯ О ПРОДУКТАХ (сравнение по цене) ===")
    print(f"{p1} == {p2} ? {p1 == p2}")   # вызывается __eq__
    print(f"{p3} < {p4} ? {p3 < p4}")     # вызывается __lt__

    print("\n=== СТАТИСТИКА ЗАКАЗОВ (через методы класса) ===")
    print(f"Всего заказов: {Order.get_total_orders()}")
    print(f"Общая сумма всех заказов: ${Order.get_total_sum():.2f}")

    print("\n=== ПРОВЕРКА СТАТИЧЕСКИХ МЕТОДОВ СКИДОК ===")
    test_price = 100
    print(f"Цена {test_price}, сезонная скидка: {Discount.seasonal_discount(test_price)}")
    print(f"Цена {test_price}, промокод SAVE20: {Discount.promo_discount(test_price, 'SAVE20')}")
    print(f"Цена {test_price}, промокод неверный: {Discount.promo_discount(test_price, 'WRONG')}")