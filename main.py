from character import Character

# creates the 3 characters and stores them in a list
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]


# displays the characters and checks if the player chose a valid number
def choose_character(message):
    for i in range(len(characters)):
        print(f"{i + 1}. {characters[i].name}")

    choice = input(message)
    if choice == "1" or choice == "2" or choice == "3":
        # subtract 1 because the list starts at index 0 but the menu starts at 1
        return characters[int(choice) - 1]
    print("Invalid character")
    return None


# lets the player edit a character without changing their health or potions
def edit_profile(character):
    print("\nEDIT CHARACTER PROFILE")
    print("1. Change name")
    print("2. Change role")
    print("3. Change attack power")
    print("4. Return to main menu")

    choice = input("Choose an option: ")
    if choice == "1":
        if character.change_name(input("Enter a new name: ")):
            character.show_info()
    elif choice == "2":
        if character.change_role(input("Enter a new role (warrior, mage, archer): ")):
            character.show_info()
    elif choice == "3":
        new_power = input("Enter a new attack power: ").strip()
        if new_power.isdecimal():
            if character.change_attack_power(int(new_power)):
                character.show_info()
        else:
            print("Attack power has to be a whole number from 1 to 50")
    elif choice == "4":
        return
    else:
        print("Invalid option")


# keeps running the main menu until the player chooses to exit
while True:
    print("\nADVENTURE ARENA")
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        for character in characters:
            character.show_info()
    elif choice == "2":
        attacker = choose_character("Choose an attacker: ")
        if attacker is None:
            continue
        target = choose_character("Choose a target: ")
        if target is None:
            continue
        if attacker == target:
            print("A character cannot attack themselves")
        else:
            attacker.attack(target)
    elif choice == "3":
        character = choose_character("Choose a character: ")
        if character is not None:
            character.use_potion()
    elif choice == "4":
        character = choose_character("Choose a character: ")
        if character is not None:
            character.train()
    elif choice == "5":
        character = choose_character("Choose a character: ")
        if character is not None:
            character.rest()
    elif choice == "6":
        character = choose_character("Choose a character: ")
        if character is not None:
            edit_profile(character)
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid option")


# Reflection questions
# 1. The name of the class is Character and the 3 variables are nova, ember, and ash.
# 2. nova is self because nova is the one calling the method. ember is target because it is passed into the method.
# 3. Each character has its own health and the attack method only changes the health of the target, which is ember.
# 4. The health would be set to 0 instead of -15 and the character would be knocked out.
# 5. The menu uses the name attribute of the object instead of the name of the variable that refers to the object.
