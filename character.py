class Character:
    # sets the starting stats for each character
    def __init__(self, name, role, attack_power):
        if type(attack_power) is not int or attack_power < 1 or attack_power > 50:
            raise ValueError("Attack power has to be a whole number from 1 to 50")
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    # displays all the stats of the character
    def show_info(self):
        print(f"{self.name} | {self.role.capitalize()} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")

    # subtracts the attack power from the target object's health instead of self.health
    def attack(self, target):
        if self.health == 0:
            print(f"{self.name} is knocked out and cannot attack")
        elif target.health == 0:
            print(f"{target.name} is already knocked out")
        else:
            target.health -= self.attack_power
            if target.health < 0:
                target.health = 0
            print(f"{self.name} attacks {target.name} for {self.attack_power} damage.")
            print(f"{target.name} has {target.health}/100 health remaining.")
            if target.health == 0:
                print(f"{target.name} was knocked out")

    # uses one potion to heal the character without going over 100 health
    def use_potion(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and needs to rest")
        elif self.health == 100:
            print(f"{self.name} is already at full health")
        elif self.potions == 0:
            print(f"{self.name} has no potions left")
        else:
            self.potions -= 1
            self.health += 25
            if self.health > 100:
                self.health = 100
            print(f"{self.name} now has {self.health}/100 health and {self.potions} potions left")

    # increases attack power by 5 unless the character is knocked out
    def train(self):
        if self.health == 0:
            print(f"{self.name} needs to rest before training")
        else:
            self.attack_power += 5
            if self.attack_power > 50:
                self.attack_power = 50
            print(f"{self.name} now has {self.attack_power} attack power")

    # restores 30 health and can also revive a knocked out character
    def rest(self):
        self.health += 30
        if self.health > 100:
            self.health = 100
        print(f"{self.name} now has {self.health}/100 health")

    # changes the name as long as the new name is not blank
    def change_name(self, new_name):
        new_name = new_name.strip()
        if new_name == "":
            print("Name cannot be blank")
            return False
        self.name = new_name
        return True

    # checks if the new role is one of the 3 available roles
    def change_role(self, new_role):
        new_role = new_role.strip().lower()
        if new_role == "warrior" or new_role == "mage" or new_role == "archer":
            self.role = new_role
            return True
        print("Invalid role")
        return False

    # changes the attack power if the new value is within the allowed range
    def change_attack_power(self, new_power):
        if type(new_power) is int and 1 <= new_power <= 50:
            self.attack_power = new_power
            return True
        print("Attack power has to be a whole number from 1 to 50")
        return False
