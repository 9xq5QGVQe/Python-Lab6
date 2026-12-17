class Building:
    def __init__(house, area, pricem2, people):
        house.area = area
        house.pricem2 = pricem2
        house.people = people

    def endcost(house):
        return house.area * house.pricem2

    def __lt__(house, secondh):
        if type(house) != type(secondh):
            raise TypeError("Здания разного класса")
        return house.endcost() < secondh.endcost()

class Village(Building):
    def __init__(house, area, pricem2, people, garden):
        super().__init__(area, pricem2, people)
        house.garden = garden

    def peoplecost(house):
        return house.endcost() / house.people

class Apartment(Building):
    def __init__(house, area, pricem2, people, apartments):
        super().__init__(area, pricem2, people)
        house.apartments = apartments

    def peoplecost(house):
        if house.people == 0:
            return None
        return house.endcost() / house.people

house1 = Village(100, 50000, 4, 600)
house2 = Village(120, 60000, 5, 800)
cityhouse = Apartment(3000, 90000, 150, 60)

print("Деревенский дом")
print("Площадь огорода:", house1.garden, "кв. м")
print("Общая стоимость:", house1.endcost(), "руб.")
print("На одного жильца:", house1.peoplecost(), "руб.")

print("\nМногоквартирный городской дом")
print("Количество квартир:", cityhouse.apartments)
print("Общая стоимость:", cityhouse.endcost(), "руб.")
print("На одного жильца:", cityhouse.peoplecost(), "руб.")

print("\nПервый деревенский дом дешевле второго?", house1 < house2)
try:
    print(house1 < cityhouse)
except TypeError as error:
    print(error)