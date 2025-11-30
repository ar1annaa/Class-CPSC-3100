def main():

    import pet_class

    name_input = input("Enter the name of the pet: ")
    animal_type = input("Enter the type of animal: ")
    age_input = int(input("Enter the age of the pet: "))

    print("Here is the data you entered")

    user_pet = pet_class.Pet(name_input, animal_type, age_input)

    print(user_pet)

main()

