from dungeon_and_dragons.models.entity import Entity
from dungeon_and_dragons.systems.item_generator import generate_random_item, generate_item_by_rarity
import json
from pathlib import Path
import os
from dungeon_and_dragons.models.item import Item



def open_inventory_json():
    path = os.path.join(os.path.dirname(__file__), '..', 'data', 'inventory.json')
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


class Player(Entity):
    def __init__(self, name, x, y, hp, max_hp,
                 attack_power, defense, level=1, exp=5): #slots - Это список являющийся инвентарём, и каждый отдельный индекс - определённая ячейка инвенторая (основная рука, голова, тело, ноги, вторая рука, амулет)
        super().__init__(name, x, y, hp, max_hp, attack_power, defense)
        self.level = level
        self.exp = exp
        self.next_level_exp = 20
        self.equipment_slots = [0, 0, 0, 0, 0, 0]
        self.inventory = []
        if not Path(Path(__file__).parent.parent / "data" / "inventory.json").exists():
            inventory_file = self.equipment_slots
            self.inventory = []
        else:
            inventory_file = open_inventory_json()
            for i in inventory_file:
                if not i.isdigit():
                    break
                self.equipment_slots[int(i)] = inventory_file[i]
            for i in self.equipment_slots:
                if i != 0:
                    item = Item(
                        name=i["name"],
                        rarity=i["rarity"],
                        function=i["function"],
                        reverse_function=i["reverse_function"],
                        slot=i["slot"])
                    self.equipment_slots[self.equipment_slots.index(i)] = item
                    item.activate(self)
            self.inventory = inventory_file["inventory"]



    def get_item(self, item):
        if item.slot == None:
            self.inventory.append(item)
        else:
            if player.equipment_slots[item.slot] == 0:
                print(f"Получено: {item.name}")
                self.equipment_slots[item.slot] = item
                item.activate(self)
            else:
                if player.equipment_slots[item.slot].rarity < item.rarity:
                    print(f"Заменено: {player.equipment_slots[item.slot].name} на {item.name}")
                    self.equipment_slots[item.slot].deactivate(self)
                    self.equipment_slots[item.slot] = item
                    item.activate(self)
                else:
                    print(f"Вам выпал {item.name}, но слот занят {player.equipment_slots[item.slot].name}")
        self.save_inventory()


    def remove_item(self, slot):
        item = player.equipment_slots[slot]
        item.deactivate()
        player.slots[slot] = 0
        self.save_inventory()


    def update_inventory(self):
        for item in self.equipment_slots:
            if item == 0:
                continue
            item.deactivate(self)
            item.activate(self)


    def save_inventory(self):
        data = {}
        index = 0
        for i in self.equipment_slots:
            if i != 0:
                data[index] = {"name": i.name,
                               "rarity": i.rarity,
                               "function": i.function,
                               "reverse_function": i.reverse_function,
                               "slot": i.slot}
            else:
                data[index] = i
            index += 1
        data["inventory"] = self.inventory
        with open(Path(__file__).parent.parent / "data" / "inventory.json", "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)



player = Player(
            name="Hero",
            x=0, y=0,
            hp=30, max_hp=30,
            attack_power=5,
            defense=2
        )


