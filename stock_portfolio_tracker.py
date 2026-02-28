def main() :
    stock_prices = {
        "AAPL" : 180,
        "TSLA" : 250,
        "AMZ"  : 160,
        "BITCOIN" : 190,
        }
    print("\t\tWELCOME TO STOCK MARKET\n")
    print("Here you can invest the money\n")
    print("Present stocks and their prices are :")
    print(stock_prices)
    print()
    total_invest = 0
    file = open("portfolio.txt","w")

    while (True):
        
        user = input("Enter the stock code :").upper()
        if user in stock_prices:
            
            while(True):
                
                try:
                    qnt = float(input("Enter the quantity of stock : "))
                    if qnt <= 0:
                        print("Quantity must be greater than 0\n")
                    else:
                        break
                except ValueError:
                    print("Please enter a valid numeric value\n")
            
            invest = stock_prices[user] * qnt
            total_invest += invest
            print("Present Investment : ",invest)
            print()
            file.write(f"Stock : {user}\n")
            file.write(f"Stock Quantity : {qnt}\n")
            file.write(f"Investment : {invest}\n\n" )
            while(True):
                again = input("Do you want to add one more stock (yes/no) : ").lower()
                if again == "no" :
                    file.write(f"Total Investment :{total_invest}\n")
                    file.close()
                    print(f"\nTotal investment value : {total_invest}")
                    print("Data saved in portfolio text file")
                    print("Thank you for visiting stocks")
                    return
                elif again == "yes" :
                    print("\nPresent stocks and their prices are :")
                    print(stock_prices)
                    print()
                    break
                else :
                    print("Please enter either yes or no")
                
        else :
            print("Invalid stock code. Please enter valid code below\n")
main()
