
def main():

    user_password = input("Enter a password: ")

    # preconditions

    is_long_enough = len(user_password) >= 8
    is_alnum = user_password.isalnum()

    has_upper = False
    has_lower = False
    has_digit = False

    for character in user_password:

        if character.isupper():

            has_upper = True

        elif character.islower():

            has_lower = True

        elif character.isdigit():

            has_digit = True

    if (is_long_enough and is_alnum and has_upper and has_lower and has_digit):
        print("Password is valid!")

    else:

        print("Password is invalid! :(")

        if not is_long_enough:
            print("Password is not long enough. It must be 8 characters in length")
            
        if not has_upper:
            print("Must contain at least one uppercase letter!!")
        if not has_lower:
            print("Must contain at least one lowercase letter!!")
        if not has_digit:
            print("Must contain 1 digit!")
        if not is_alnum:
              print("No symbols like !, @, #, or spaces).")
            
            




main()
