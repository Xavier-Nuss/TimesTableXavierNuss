
#This asks the use for the length
usernumber = float(input("Enter a positive number: "))
#This is the mutliplyer that will be used to mutliply the user number by
mutliplyer = 10
#This is the loop that will keep mutliply the user number by the mutliplyer
while True:
    #This checks if the mutliplyer is between 10 and 20
    if mutliplyer >= 10 and mutliplyer <= 20:
        #This prints the result of the mutliplyer and the user number
        print(usernumber * mutliplyer)
        #This adds 1 to the mutliplyer so it will keep mutliply the user number by the next number
        mutliplyer += 1