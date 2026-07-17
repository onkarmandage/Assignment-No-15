from functools import reduce
Even=lambda No1,No2: No1 if No1 < No2 else No2

def main():
    Data=[10,41,52,8,12,45,32]
    print("Input Data is",Data)

    RData=reduce(Even,Data)
    print("Minimum no is",RData)


if __name__=="__main__":
    main()