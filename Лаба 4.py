if __name__ == "__main__":
    class Vehicle:
        """
        Базовый класс, описывающий транспортное средство.
        """

        def __init__(self, brand: str, max_speed: int, fuel_type: str) -> None:
            """
            Создаёт объект транспортного средства.

            :param brand: Марка транспортного средства.
            :param max_speed: Максимальная скорость в км/ч.
            :param fuel_type: Тип топлива.
            """
            self.brand = brand
            self.max_speed = max_speed
            self.fuel_type = fuel_type

        def move(self, distance: float) -> str:
            """
            Описывает движение транспортного средства.

            :param distance: Пройденное расстояние в километрах.
            :return: Строка с описанием движения.
            """
            return f"{self.brand} проехал(а) {distance} км."

        def stop(self) -> str:
            """
            Описывает остановку транспортного средства.

            :return: Строка с сообщением об остановке.
            """
            return f"{self.brand} остановился(ась)."

        def __str__(self) -> str:
            """
            Возвращает удобочитаемое представление объекта.

            :return: Строка с основной информацией.
            """
            return (
                f"Транспортное средство: {self.brand}, "
                f"максимальная скорость: {self.max_speed} км/ч, "
                f"тип топлива: {self.fuel_type}"
            )

        def __repr__(self) -> str:
            """
            Возвращает официальное представление объекта.

            :return: Строка для разработчика.
            """
            return (
                f"Vehicle(brand='{self.brand}', "
                f"max_speed={self.max_speed}, "
                f"fuel_type='{self.fuel_type}')"
            )


    class Car(Vehicle):
        """
        Дочерний класс, описывающий легковой автомобиль.
        """

        def __init__(self, brand: str, max_speed: int, fuel_type: str, doors: int) -> None:
            """
            Создаёт объект автомобиля.

            :param brand: Марка автомобиля.
            :param max_speed: Максимальная скорость в км/ч.
            :param fuel_type: Тип топлива.
            :param doors: Количество дверей.
            """
            super().__init__(brand, max_speed, fuel_type)
            self.doors = doors

        def move(self, distance: float) -> str:
            """
            Переопределённый метод движения автомобиля.

            Причина переопределения:
            базовый класс описывает движение транспорта в общем виде,
            а для автомобиля уточняется его поведение.

            :param distance: Пройденное расстояние в километрах.
            :return: Строка с описанием движения автомобиля.
            """
            return f"Автомобиль {self.brand} комфортно проехал {distance} км."

        def open_trunk(self) -> str:
            """
            Открывает багажник автомобиля.

            :return: Строка с сообщением об открытии багажника.
            """
            return f"У автомобиля {self.brand} багажник открыт."

        def __str__(self) -> str:
            """
            Возвращает удобочитаемое представление автомобиля.

            :return: Строка с основной информацией об автомобиле.
            """
            return (
                f"Автомобиль: {self.brand}, "
                f"максимальная скорость: {self.max_speed} км/ч, "
                f"тип топлива: {self.fuel_type}, "
                f"количество дверей: {self.doors}"
            )

        def __repr__(self) -> str:
            """
            Возвращает официальное представление автомобиля.

            :return: Строка для разработчика.
            """
            return (
                f"Car(brand='{self.brand}', "
                f"max_speed={self.max_speed}, "
                f"fuel_type='{self.fuel_type}', "
                f"doors={self.doors})"
            )


    if __name__ == "__main__":
        vehicle = Vehicle("Volvo", 140, "дизель")
        car = Car("Toyota", 180, "бензин", 4)

        print(vehicle)
        print(repr(vehicle))
        print(vehicle.move(12.5))
        print(vehicle.stop())

        print()

        print(car)
        print(repr(car))
        print(car.move(25))
        print(car.stop())
        print(car.open_trunk())