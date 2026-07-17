from functools import reduce
Sum=lambda No1,No2 :No1+No2

def main():
    Data=[1,2,3,4,5,6,7,8,9,10]
    print("Input Data is ",Data)

    RData=reduce(Sum,Data)
    print("After Reduce Data is ",RData)

if __name__=="__main__":
    main()