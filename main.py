class Car:
    def __init__(self, brand, model, price_per_day):
        self.brand = brand
        self.model = model
        self.price_per_day = price_per_day
        self.is_rented = False

    def rent(self, days):
        if self.is_rented:
            print(self.brand, self.model, "allaqachon band")
            return 0
        else:
            self.is_rented = True
            cost = self.price_per_day * days
            print(self.brand, self.model, "ijaraga berildi")
            return cost

    def return_car(self):
        if not self.is_rented:
            print(self.brand, self.model, "bo'sh")
        else:
            self.is_rented = False
            print(self.brand, self.model, "qaytarildi")

    def show_info(self):
        status = "Band" if self.is_rented else "Bo'sh"
        print(self.brand, self.model, "-", self.price_per_day, "so'm/kun -", status)


class RentalSystem:
    def __init__(self):
        self.cars = []

    def add_car(self, car):
        self.cars.append(car)

    def show_cars(self):
        for car in self.cars:
            car.show_info()

    def rent_car(self, index, days):
        if index < len(self.cars):
            cost = self.cars[index].rent(days)
            print("To'lov:", cost)
        else:
            print("Noto'g'ri indeks")


def main():
    c1 = Car("Chevrolet", "Cobalt", 200000)
    c2 = Car("Chevrolet", "Malibu", 350000)

    system = RentalSystem()

    system.add_car(c1)
    system.add_car(c2)

    system.show_cars()

    system.rent_car(0, 3)

    system.show_cars()

    c1.return_car()

main()
