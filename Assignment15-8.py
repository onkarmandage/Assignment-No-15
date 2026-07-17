Div=lambda No:No%3==0 and No%5==0

def main():
    Data=[1,2,30,4,5,6,7,8,9,15]
    print("Input Data is",Data)

    FData=list(filter(Div,Data))
    print("Divisible by 3 & 5 is",FData)

if __name__=="__main__":
    main()