
class Pet:
    def __init__(self, name, animal_type):
        self.name = name
        self.animal_type = animal_type

    def make_sound(self):
        
        pass # general pets don't make a sound


class Dog(Pet):
    def __init__(self, name):
        
        Pet.__init__(self, name, "Dog")

    def make_sound(self):
        
        return "says Woof!"

class Cat(Pet):
    def __init__(self, name):
        Pet.__init__(self, name, "Cat")

    def make_sound(self):
        return "says Meow!"

class Bird(Pet):
    def __init__(self, name):
        Pet.__init__(self, name, "Bird")

    def make_sound(self):
        return "says Tweet!"

def print_menu():

    print("\nPet Menu")
    print("1. Add Dog")
    print("2. Add Cat")
    print("3. Add Bird")
    print("4. Show All Pets")
    print("5. Exit")

def add_dog(pets_list):
   
    name = input("Enter dog's name: ")
    new_pet = Dog(name)
    pets_list.append(new_pet)
    print(f"{name} the Dog has been added.")

def add_cat(pets_list):

    name = input("Enter cat's name: ")
    new_pet = Cat(name)
    pets_list.append(new_pet)
    print(f"{name} the Cat has been added.")

def add_bird(pets_list):

    name = input("Enter bird's name: ")
    new_pet = Bird(name)
    pets_list.append(new_pet)
    print(f"{name} the Bird has been added.")

def show_pets(pets_list):
  
    print("\nYour Pets:")

    if not pets_list:
        print("You have no pets yet.")
        return 

    for pet in pets_list:
        
        sound = pet.make_sound() 
      
        print(f"{pet.name} the {pet.animal_type} {sound}")

def main():
    pets = []  # the list of pets  lives here
    
    while True:

        print_menu()
        choice = input("Enter choice: ")

        if choice == '1':
            add_dog(pets)  
        elif choice == '2':
            add_cat(pets)  
        elif choice == '3':
            add_bird(pets)
        elif choice == '4':
            show_pets(pets) 
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()