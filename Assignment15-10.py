Even=lambda No:No%2==0 

def main():
    Data=[1,2,3,4,5,6,7,8,9,10]
    print("Input Data is",Data)

    FData=list(filter(Even,Data))
    print("count of even No is")
    print(len(FData))

if __name__=="__main__":
    main()