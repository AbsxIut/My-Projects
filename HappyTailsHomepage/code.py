#Diego Arocho
#5/4/2026
#Happy Tails Anti-surrender Homepage
#P.S Run this in a nice IDE with real time output since it doesn't look proper on IDLE because of the loop
#This is the fixed version on the spell checks, I'm not sure if I had to submit the original one, or this one with corrected mistakes after the testing and PMR.

def ourResearch():
    print("Unfortunately, owners give up their pets mostly because of human problems and not because something is wrong with their pet. Such as having too many animals and housing problems. And pet behavior problems being the only reason for pets. Cats are often surrendered the most with a rate of 79%! While Dogs have a rate of 62%. People tend to adopt pets because they feel good when they give home to an animal that really needs one. People also like that they are older and don’t have to deal with puppy messes and training.")

#int so there's no decimal points, looks cleaner.
def averageAge():
    ages = [2, 4, 6, 8, 10, 12, 14, 16, 18]
    sumy = sum(ages)
    listy = len(ages)
    listAverage = int(sumy / listy)
    print("There's a vast diversity and amount of ages that pets get surrendered, but for the most popular pets, which are dogs and cats, it can vary between ages of," + str(ages) + " and maybe even a bit more.")
    print("But doing the math, the average age in which these pets are surrendered is " + str(listAverage) + " years. You can see our research for more info or complete our surveys.")

def surveySurrender():
    print("Why are you giving up your pet?")
    print("1. Housing problems")
    print("2. Behavior issues with Pet")
    print("3. Got too many pets!")
    surrenderAnswer = input("Enter 1, 2, or 3: ")

    if surrenderAnswer == "1" or surrenderAnswer == "3":
        print("If that's the case, then STRONGLY consider handing one of your pets down to a trusted family member, friend, before opting for a shelter.")
    elif surrenderAnswer == "2":
        print("There are professional pet trainers that specialize in this, no matter your pet's age! Please try this before surrendering.")
    else:
        print("Please enter a valid answer.")


def surveyAdopt():
    print("What are you looking for in a pet?")
    print("1. A pet to raise")
    print("2. A pet that is already trained")
    adoptAnswer = input("Pick 1 or 2:")

    if adoptAnswer == "1":
        print("A pup or any other baby pet will fit you just fine! We've got some small furry friends that are waiting to be loved!")
    elif adoptAnswer == "2":
        print("An older pet will fit your needs! We've got some furry friends that are waiting to be loved!")
    else:
        print("Please enter a valid answer.")

def main():
    infoAnswer = input("Hello! What is your name?:")

    while True:
        print("|Hello and welcome to Happy tails homepage!|")
        print("|1: Our research|")
        print("|2: Adopting a pet|")
        print("|3: Giving up a pet|")
        print("|4: Show average age of pets given up (Dogs and cats)|")
        print("|5: Exit|")
        select = input("Hello, " + infoAnswer + "! Select your option to navigate:")

        if select == "1":
            ourResearch()
        elif select == "2":
            surveyAdopt()
        elif select == "3":
            surveySurrender()
        elif select == "4":
            averageAge()
        elif select == "5":
            print("Goodbye, " + infoAnswer + ". Thank you for visiting the Happy Tails homepage!")
            break
        else:
            print("Choose between 1|2|3|4|5 please.")

main()