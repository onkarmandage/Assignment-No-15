from functools import reduce
Product=lambda No1,No2 :No1*No2

def main():
    Data=[1,2,3,4,5]
    print("Input Data is ",Data)

    RData=reduce(Product,Data)
    print("After Reduce Data is ",RData)

if __name__=="__main__":
    main()