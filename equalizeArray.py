def equalizeArray(len,array):
    
    hashmap={}
    for iteracion in array :
        if iteracion in hashmap:
            hashmap[iteracion]=hashmap[iteracion]+1
        else:
            hashmap[iteracion]=1
        
    max_value=max(hashmap.values())
    answer= len-max_value
    print(answer)


if __name__=='__main__' :
    
    print('Please tell me the lenght of the array: ')
    len=int(input())
    print('Please write the array separeta by a space: ')
    array=list(map(int,input().split()))
    equalizeArray(len,array)
