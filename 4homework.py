import abc
from typing import List, Optional

class Vehicle(abc.ABC):
    _id_counter = 0

    def __init__(self, brand: str, model: str, year: int, mileage: float = 0.0, fuel: float = 100.0):
        Vehicle._id_counter += 1
        self.id = Vehicle._id_counter
        self.brand = brand
        self.model = model
        self.year = year
        if mileage < 0:
            raise ValueError("Пробег не может быть отрицательным")
        self.__mileage = mileage
        if fuel < 0 or fuel > 100:
            raise ValueError("Топливо должно быть в пределах 0–100%")
        self.__fuel = fuel
        self._engine_running = False

    def get_fuel(self) -> float:
        return self.__fuel

    def refuel(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("Количество топлива для заправки не может быть отрицательным")
        new_fuel = self.__fuel + amount
        if new_fuel > 100:
            self.__fuel = 100.0
            print(f"Бак полностью заправлен (100%). Избыток {new_fuel - 100:.1f}% проигнорирован.")
        else:
            self.__fuel = new_fuel
            print(f"Заправлено {amount}%. Текущий уровень: {self.__fuel}%.")

    def consume_fuel(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("Расход топлива не может быть отрицательным")
        if self.__fuel - amount < 0:
            raise ValueError("Недостаточно топлива для выполнения операции")
        self.__fuel -= amount

    @property
    def mileage(self) -> float:
        return self.__mileage

    def _add_mileage(self, km: float) -> None:
        if km <= 0:
            raise ValueError("Пробег можно увеличить только на положительное значение")
        self.__mileage += km

    def start_engine(self) -> None:
        if not self._engine_running:
            self._engine_running = True
            print("Двигатель запущен.")
        else:
            print("Двигатель уже работает.")

    def stop_engine(self) -> None:
        if self._engine_running:
            self._engine_running = False
            print("Двигатель заглушен.")
        else:
            print("Двигатель уже не работает.")

    @abc.abstractmethod
    def fuel_consumption_rate(self) -> float:
        pass

    def drive(self, km: float) -> None:
        if km <= 0:
            raise ValueError("Расстояние должно быть положительным числом")
        if not self._engine_running:
            self.start_engine()

        required_fuel = (km * self.fuel_consumption_rate()) / 100.0
        if self.get_fuel() < required_fuel:
            raise ValueError(f"Недостаточно топлива. Требуется {required_fuel:.1f}%, в баке {self.get_fuel():.1f}%")

        self.consume_fuel(required_fuel)
        self._add_mileage(km)
        print(f"Проехали {km} км. Текущий пробег: {self.mileage} км. Остаток топлива: {self.get_fuel():.1f}%.")

    @abc.abstractmethod
    def info(self) -> str:
        pass

    @abc.abstractmethod
    def service(self) -> None:
        pass

    def __str__(self) -> str:
        return f"[{self.id}] {self.brand} {self.model} ({self.year})"


class Car(Vehicle):
    def __init__(self, brand: str, model: str, year: int, doors: int, body_type: str,
                 mileage: float = 0.0, fuel: float = 100.0):
        super().__init__(brand, model, year, mileage, fuel)
        self.doors = doors
        self.body_type = body_type

    def fuel_consumption_rate(self) -> float:
        return 8.0

    def info(self) -> str:
        return (f"Легковой автомобиль\n{self.brand} {self.model}\n"
                f"Год: {self.year}\nПробег: {self.mileage} км\n"
                f"Дверей: {self.doors}, кузов: {self.body_type}\n"
                f"Топливо: {self.get_fuel():.1f}%")

    def service(self) -> None:
        print(f"Обслуживание легкового автомобиля {self.brand} {self.model}:")
        print(" - Замена масла и фильтров")


class Truck(Vehicle):
    def __init__(self, brand: str, model: str, year: int, max_load: float,
                 mileage: float = 0.0, fuel: float = 100.0):
        super().__init__(brand, model, year, mileage, fuel)
        self.max_load = max_load

    def fuel_consumption_rate(self) -> float:
        return 25.0

    def info(self) -> str:
        return (f"Грузовик\n{self.brand} {self.model}\n"
                f"Год: {self.year}\nПробег: {self.mileage} км\n"
                f"Макс. груз: {self.max_load} тонн\n"
                f"Топливо: {self.get_fuel():.1f}%")

    def service(self) -> None:
        print(f"Обслуживание грузовика {self.brand} {self.model}:")
        print(" - Замена масла и проверка гидравлики")


class Motorcycle(Vehicle):
    def __init__(self, brand: str, model: str, year: int, engine_volume: int,
                 mileage: float = 0.0, fuel: float = 100.0):
        super().__init__(brand, model, year, mileage, fuel)
        self.engine_volume = engine_volume

    def fuel_consumption_rate(self) -> float:
        return 4.5

    def info(self) -> str:
        return (f"Мотоцикл\n{self.brand} {self.model}\n"
                f"Год: {self.year}\nПробег: {self.mileage} км\n"
                f"Объём двигателя: {self.engine_volume} см³\n"
                f"Топливо: {self.get_fuel():.1f}%")

    def service(self) -> None:
        print(f"Обслуживание мотоцикла {self.brand} {self.model}:")
        print(" - Замена цепи и смазка")


class Bus(Vehicle):
    def __init__(self, brand: str, model: str, year: int, seats: int,
                 mileage: float = 0.0, fuel: float = 100.0):
        super().__init__(brand, model, year, mileage, fuel)
        self.seats = seats

    def fuel_consumption_rate(self) -> float:
        return 30.0

    def info(self) -> str:
        return (f"Автобус\n{self.brand} {self.model}\n"
                f"Год: {self.year}\nПробег: {self.mileage} км\n"
                f"Количество мест: {self.seats}\n"
                f"Топливо: {self.get_fuel():.1f}%")

    def service(self) -> None:
        print(f"Обслуживание автобуса {self.brand} {self.model}:")
        print(" - Проверка пассажирских сидений и систем безопасности")


class Fleet:
    def __init__(self):
        self.vehicles: List[Vehicle] = []

    def add_vehicle(self, vehicle: Vehicle) -> None:
        self.vehicles.append(vehicle)
        print(f"Транспорт {vehicle} добавлен в парк.")

    def remove_vehicle(self, vehicle_id: int) -> bool:
        for v in self.vehicles:
            if v.id == vehicle_id:
                self.vehicles.remove(v)
                print(f"Транспорт с id {vehicle_id} удалён.")
                return True
        print(f"Транспорт с id {vehicle_id} не найден.")
        return False

    def find_vehicle(self, vehicle_id: int) -> Optional[Vehicle]:
        for v in self.vehicles:
            if v.id == vehicle_id:
                return v
        return None

    def show_all(self) -> None:
        if not self.vehicles:
            print("Парк пуст.")
            return
        print("\n=== Весь транспорт ===")
        for v in self.vehicles:
            print(f"{v} | Пробег: {v.mileage} км | Топливо: {v.get_fuel():.1f}%")
        print("=======================")

    def service_all(self) -> None:
        if not self.vehicles:
            print("Парк пуст.")
            return
        for v in self.vehicles:
            v.service()

    def drive_vehicle(self, vehicle_id: int, km: float) -> None:
        v = self.find_vehicle(vehicle_id)
        if v is None:
            print(f"Транспорт с id {vehicle_id} не найден.")
            return
        try:
            v.drive(km)
        except ValueError as e:
            print(f"Ошибка: {e}")

    def sort_by_year(self) -> List[Vehicle]:
        return sorted(self.vehicles, key=lambda v: v.year)

    def sort_by_mileage(self) -> List[Vehicle]:
        return sorted(self.vehicles, key=lambda v: v.mileage)


class Driver:
    def __init__(self, full_name: str, age: int, experience: int, license_category: str):
        self.full_name = full_name
        self.age = age
        self.experience = experience
        self.license_category = license_category
        self.assigned_vehicle: Optional[Vehicle] = None

    def assign_vehicle(self, vehicle: Vehicle) -> None:
        if self.assigned_vehicle is not None:
            print(f"Водитель {self.full_name} освобождён от {self.assigned_vehicle}")
        self.assigned_vehicle = vehicle
        print(f"Водитель {self.full_name} назначен на {vehicle}")

    def remove_vehicle(self) -> None:
        if self.assigned_vehicle is None:
            print(f"У водителя {self.full_name} нет назначенного транспорта.")
            return
        print(f"Транспорт {self.assigned_vehicle} откреплён от водителя {self.full_name}.")
        self.assigned_vehicle = None

    def show_vehicle(self) -> None:
        if self.assigned_vehicle is None:
            print(f"Водитель {self.full_name} не закреплён ни за одной машиной.")
        else:
            print(f"Водитель {self.full_name} управляет: {self.assigned_vehicle}")
            print(self.assigned_vehicle.info())

    def __str__(self) -> str:
        vehicle_info = f"на {self.assigned_vehicle.brand} {self.assigned_vehicle.model}" if self.assigned_vehicle else "без машины"
        return (f"Водитель: {self.full_name}, возраст: {self.age}, стаж: {self.experience} лет, "
                f"категория: {self.license_category}, {vehicle_info}")


def create_vehicle_interactive():
    print("\nВыберите тип транспорта:")
    print("1. Легковой автомобиль")
    print("2. Грузовик")
    print("3. Мотоцикл")
    print("4. Автобус")
    choice = input("Ваш выбор (1-4): ").strip()

    brand = input("Марка: ").strip()
    model = input("Модель: ").strip()
    year = int(input("Год выпуска: "))
    if year <= 0:
        raise ValueError("Год выпуска должен быть положительным числом")

    mileage = float(input("Начальный пробег (км) [0]: ") or 0)
    fuel = float(input("Начальный уровень топлива (%) [100]: ") or 100)

    if choice == "1":
        doors = int(input("Количество дверей: "))
        body_type = input("Тип кузова (седан, хэтчбек, ...): ").strip()
        return Car(brand, model, year, doors, body_type, mileage, fuel)
    elif choice == "2":
        max_load = float(input("Максимальная грузоподъёмность (тонн): "))
        return Truck(brand, model, year, max_load, mileage, fuel)
    elif choice == "3":
        engine_volume = int(input("Объём двигателя (см³): "))
        return Motorcycle(brand, model, year, engine_volume, mileage, fuel)
    elif choice == "4":
        seats = int(input("Количество пассажирских мест: "))
        return Bus(brand, model, year, seats, mileage, fuel)
    else:
        print("Неверный выбор.")
        return None


def main():
    fleet = Fleet()
    drivers: List[Driver] = []

    fleet.add_vehicle(Car("BMW", "M5", 2022, 4, "седан", 15000, 80))
    fleet.add_vehicle(Truck("MAN", "TGX", 2020, 18, 50000, 60))
    fleet.add_vehicle(Motorcycle("Yamaha", "YZF-R1", 2021, 998, 3000, 50))
    fleet.add_vehicle(Bus("Mercedes", "Tourismo", 2019, 45, 120000, 75))

    while True:
        print("\n" + "=" * 40)
        print("СИСТЕМА УПРАВЛЕНИЯ АВТОПАРКОМ")
        print("=" * 40)
        print("1  Добавить транспорт")
        print("2  Удалить транспорт")
        print("3  Показать весь транспорт")
        print("4  Найти транспорт по ID")
        print("5  Отправить на обслуживание (по ID)")
        print("6  Заправить машину")
        print("7  Проехать расстояние")
        print("8  Назначить водителя")
        print("9  Показать всех водителей")
        print("10 Сортировка")
        print("0  Выход")
        choice = input("Ваш выбор: ").strip()

        try:
            if choice == "1":
                vehicle = create_vehicle_interactive()
                if vehicle:
                    fleet.add_vehicle(vehicle)

            elif choice == "2":
                vid = int(input("Введите ID транспорта для удаления: "))
                fleet.remove_vehicle(vid)

            elif choice == "3":
                fleet.show_all()

            elif choice == "4":
                vid = int(input("Введите ID транспорта: "))
                v = fleet.find_vehicle(vid)
                if v:
                    print("\n" + v.info())
                else:
                    print("Транспорт не найден.")

            elif choice == "5":
                vid = int(input("Введите ID транспорта для обслуживания: "))
                v = fleet.find_vehicle(vid)
                if v:
                    v.service()
                else:
                    print("Транспорт не найден.")

            elif choice == "6":
                vid = int(input("Введите ID машины для заправки: "))
                v = fleet.find_vehicle(vid)
                if v:
                    amount = float(input("Сколько процентов заправить: "))
                    v.refuel(amount)
                else:
                    print("Транспорт не найден.")

            elif choice == "7":
                vid = int(input("Введите ID машины: "))
                km = float(input("Расстояние (км): "))
                fleet.drive_vehicle(vid, km)

            elif choice == "8":
                full_name = input("ФИО водителя: ").strip()
                driver = next((d for d in drivers if d.full_name == full_name), None)
                if driver is None:
                    age = int(input("Возраст: "))
                    experience = int(input("Стаж (лет): "))
                    license_cat = input("Категория прав (A/B/C/D): ").strip().upper()
                    driver = Driver(full_name, age, experience, license_cat)
                    drivers.append(driver)
                    print(f"Новый водитель {full_name} создан.")
                else:
                    print(f"Водитель {full_name} уже существует.")

                vid = int(input("ID транспорта для назначения: "))
                v = fleet.find_vehicle(vid)
                if v:
                    driver.assign_vehicle(v)
                else:
                    print("Транспорт не найден.")

            elif choice == "9":
                if not drivers:
                    print("Список водителей пуст.")
                else:
                    print("\n=== Водители ===")
                    for d in drivers:
                        print(d)
                    print("================")

            elif choice == "10":
                print("Сортировать по:")
                print("1. Году выпуска")
                print("2. Пробегу")
                sub = input("Ваш выбор (1-2): ").strip()
                if sub == "1":
                    sorted_list = fleet.sort_by_year()
                    print("\nТранспорт, отсортированный по году выпуска:")
                    for v in sorted_list:
                        print(f"{v} | Год: {v.year} | Пробег: {v.mileage}")
                elif sub == "2":
                    sorted_list = fleet.sort_by_mileage()
                    print("\nТранспорт, отсортированный по пробегу:")
                    for v in sorted_list:
                        print(f"{v} | Пробег: {v.mileage} км | Год: {v.year}")
                else:
                    print("Неверный выбор.")

            elif choice == "0":
                print("Выход из программы.")
                break

            else:
                print("Неизвестная команда. Попробуйте снова.")

        except ValueError as e:
            print(f"Ошибка ввода: {e}")
        except Exception as e:
            print(f"Непредвиденная ошибка: {e}")


if __name__ == "__main__":
    main() 