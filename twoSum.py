
def twoSum():
    arrayUser=[int(x) for x in input("Please write all the numbers separated by a space: ").split()]
    print(arrayUser)
    target = int(input("Please write the number who are lookingUp please: "))
    hashmap = {}
    for index, number in enumerate(arrayUser):
        complement = target-number
        if complement in hashmap:
            print("Siuuuu, we found the number")
            return [hashmap[complement],index]
        hashmap[number]=index

    return "Not found"

if __name__== "__main__":
    print(twoSum())


 				