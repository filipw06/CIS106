class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker_price(self):
        return self.sticker_price

    def discount_price(self):
        return self.sticker_price * 0.90


class Sportcar(Car):
    def SportWheels(self, option):
        self.wheels = option.upper()

    def SportEngine(self, option):
        self.engine = option.upper()

    def SportInterior(self, option):
        self.interior = option.upper()

    def updated_price(self):
        price = self.discount_price()
        if self.wheels == 'Y':
            price += 1000
        if self.engine == 'Y':
            price += 3000
        if self.interior == 'Y':
            price += 2000
        return price


def main():
    cars = [Car('Toyota', 'Camry', 30000), Car('Honda', 'Civic', 25000)]
    sports = [Sportcar('BMW', '330i', 45000), Sportcar('Ford', 'Mustang', 40000)]
    for car in cars:
        print(car.get_make(), car.get_model())
        print(f'Sticker price: ${car.get_sticker_price():,.2f}')
        print(f'Discount price: ${car.discount_price():,.2f}\n')
    for car in sports:
        print(car.get_make(), car.get_model())
        print(f'Sticker price: ${car.get_sticker_price():,.2f}')
        print(f'Discount price: ${car.discount_price():,.2f}')
        for wheels in ['N', 'Y']:
            for engine in ['N', 'Y']:
                for interior in ['N', 'Y']:
                    car.SportWheels(wheels)
                    car.SportEngine(engine)
                    car.SportInterior(interior)
                    print(f'Wheels: {wheels} Engine: {engine} Interior: {interior} Price: ${car.updated_price():,.2f}')
        print()


main()
