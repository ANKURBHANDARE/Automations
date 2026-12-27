import sys
def main():
    if(len(sys.argv)==1):
        print("Unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation")
        return
        
    
    if(len(sys.argv)==2):
        if (sys.argv[1]== "--h" or sys.argv[1]=="--H"):
            print("for division ehter two numbers seprated by space")
            print(f"Example:python {sys.argv[0]} 21 7")
            return
            
        
        if (sys.argv[1]== "--u"or sys.argv[1]=="--U"):
            print(f"Usage : Python {sys.argv[0]}")
            print("enter first argument")
            print("enter second argument")
            return
            
        else:
            print("Invalid flag : use either --h or --u")
            return
            
    
    if(len(sys.argv) !=3):
        print("Invalid No of arguments")
        return
    
    print("-"*42)
    print("-------MARVELLOUS INFOSYSTEM-------")
    
  
    

    No1=int(sys.argv[1])
    No2=int(sys.argv[2])
    
    Ans=No1/No2
    print("division is :",Ans)
    print("-"*42)
    
    
if __name__ == "__main__":
    main()