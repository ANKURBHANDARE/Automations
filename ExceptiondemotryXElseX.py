def main():
    Ans=0
    try:
        print("Enter First Number:")
        No1=int(input())
        print("Enter Second Number:")
        No2=int(input())
        
        Ans=No1/No2
        
    except ZeroDivisionError:
        print("Unable to divide by 0")
    
    except  ValueError:
        print("Unable to divide with non integer value")
       
    else:
        print("division is :",Ans)
        
    finally:
        print("Inside Finally block")
    
    
    
if __name__ == "__main__":
    main()