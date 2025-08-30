

def budget_ask():
    mbudget = float(input("What's your monthly budget? $: "))
    
    numcat = int(input("How many spending categories do you want to set? "))
    cat_amount = {} #dictionary for category and amount as key and value
    for i in range(numcat):
        catName = input("Input a category name? ")
        cAmount = float(input("what's the budget for this category? "))
        cat_amount[catName] = cAmount

    totalSpent = 0

    while True:
        spendCat = input("Input one category name? ")
        if spendCat == "exit":
            break
        catSpend = input("how much have you spent in this category? ")
        if catSpend == "exit":
            break
        catSpend = float(catSpend)
    
        totalSpent += catSpend

        catBal = cat_amount[spendCat]  - catSpend
        cat_amount[spendCat] = catBal
        bal = mbudget - totalSpent
        #total_left = mbudget - totalSpent


        if catBal == 0 or bal == 0:
            print("Warning, you have exceeded your budget!")
            break
        
    print(f"Here's your budget summary: \n  Total amount spent is: {totalSpent}",
        f"\n Amount left per category is {cat_amount}", f"\n Amount left is {bal}")

    #f"\n Amount left in - is {catBal}"
    #return mbudget
    #print(cat_amount)
    #print(catBal, bal, total_left)

budget_ask()