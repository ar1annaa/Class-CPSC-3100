# this program calculates the falling distance due to the gravity based on the time

def main():
    print("Time\tFalling Distance")
    print("-------------------------------")

    # for-loop to generate time from 1 to 10
    for time in range(1, 11):
        
        distance = falling_distance(time)

        
        print(f"{time}\t{distance:.2f}")


def falling_distance(time):
    
    # the distance
    distance = (9.8 * time * time) / 2

    return distance


main()
