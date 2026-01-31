import time

def main():
    with open("C:/codershigh/ten_million_phones.txt", 'r') as file:
        numbers = [int(line.strip()) for line in file]
        num_store = 100000000*[0]
        print ("Done")
        hashers = [3457622, 85983763, 54289557]
        start_time = time.time()

        for number in numbers:
            num_store[int(number%hashers[0])] = 1 
            num_store[int(number%hashers[1])] = 1
            num_store[int(number%hashers[2])] = 1 
 
        end_time = time.time()
        print ((end_time - start_time), num_store[:1000])

    while True:
        num_check = int(input("which number do you want to check"))
        check_exist(num_check, num_store, hashers)

        continue_choice = input("Do you want to continue? (y/n): ").lower()

        if continue_choice == 'n':
            print("Goodbye!")
            break
        elif continue_choice != 'y': 
            print("Invalid Input, Exiting ... ")
            break 


def check_exist(num_check, num_store, hashers):
    
    start_time = time.time()
    a = int(num_check%hashers[0])
    b = int(num_check%hashers[1])
    c = int(num_check%hashers[2])
    if num_store[a]==1 and num_store[b] == 1 and num_store[c] == 1:
        print("number exists")
    else:
        print("SPAM!!! ")
    end_time = time.time()
    print("time taken", end_time - start_time)

if __name__ == "__main__":
    main()



