class Item:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} (вес: {self.weight})"

class Weapon(Item):
    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        self.damage = damage

    def __str__(self):
        return f"Оружие: {self.name} (вес: {self.weight}, урон: {self.damage})"

class Armor(Item):
    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        self.defense = defense

    def __str__(self):
        return f"Броня: {self.name} (вес {self.weight}, защита {self.defense})"

class Amulet(Item):
    def __init__(self, name, weight, magic_power):
        super().__init__(name, weight)
        self.magic_power = magic_power

    def __str__(self):
        return f"Амулет: {self.name} (вес {self.weight}, магия {self.magic_power})"

class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def get_armors(self):
        spisok = []
        for x in self.items:
            if isinstance(x, Armor):
                spisok.append(x)
        return spisok