Str=lambda string:len(string)>5

def main():
    Data=["om","ram","mandage","onkar","Ghalme"]
    print("Input String are ",Data )
    FData=list(filter(Str,Data))
    print("Strings are",FData)

if __name__=="__main__":
    main()