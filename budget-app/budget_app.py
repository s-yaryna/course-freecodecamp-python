# PYTHON CERTIFICATION PROJECT 2: Build a Budget App

class Category:
    """
    Description: A class imitates the simple budget app that tracks spending in different categories.
    
    Attributes: self; name; ledger.
    
    Methods: __init__(); __str__(); deposit(); withdraw(); get_balance(); transfer(); check_funds().
    """
    def __init__(self, name:str) -> None:
        """
        Description: The method that instantiate the object and assigns the attributes.
        
        Parameters: self; name.
        
        Returns: None.
        """
        self.name = name
        self.ledger = [] # list of transactions


    def __str__(self)-> str:
        """
        Description: The print method created for better readability and printing object information.
        
        Parameters: self
        
        Returns: string description
        """
        string = (f"{self.name:*^30}")

        for transaction in self.ledger:
            string += (f"\n{transaction['description']:<23.23}{transaction['amount']:>7.2f}")
        string += f"\nTotal: {self.get_balance()}"

        return string


    def deposit(self, amount:float|int, description:str = "") -> None:
        """
        Description: The method that acts as deposit action - recording positive amount to the balance history.
        
        Parameters: self, amount, description
        
        Returns: None.
        """
        self.ledger.append({"amount":amount, "description": description})
    

    def withdraw(self, amount:float|int, description:str = "" ) -> bool:
        """
        Description: The method that acts as withdraw action - recording negative amount to the balance history.
        
        Parameters: self, amount, description
        
        Returns: bool
        """
        is_enough_funds = self.check_funds(amount)
          
        if not is_enough_funds:
            return False
        else:
            self.ledger.append({"amount": - amount, "description": description})
            return True
    

    def get_balance(self) -> float|int:
        """
        Description: The method that calculates the current balance amount.
        
        Parameters: self
        
        Returns: balance(float|int)
        """
        balance = 0
        for t in self.ledger:
            balance += t["amount"]
        return balance
    

    def transfer(self,amount:float|int, category: object) -> bool:
        """
        Description: The method that acts as transfer action - recording amount to the balance history.
        
        Parameters: self, amount, category
        
        Returns: bool
        """
        is_enough_funds = self.check_funds(amount)

        if is_enough_funds:
            self.withdraw(amount,f"Transfer to {category.name}")
            category.deposit(amount,f"Transfer from {self.name}")
            return True
        else:
            return False
    

    def check_funds(self, amount:float|int) -> bool:
        """
        Description: The method that checks if the balance has the requested amount.
        
        Parameters: self, amount
        
        Returns: bool
        """
        current_balance = self.get_balance()
        if current_balance < amount:
            return False
        else:
            return True
    


def create_spend_chart(categories:list) -> str:
    """
    Description: The function that takes a list of categories and returns a bar-chart string. 
    
    Parameters: categories
    
    Returns: str
    """
    
    chart = ""
    title = "Percentage spent by category"
    chart += title
    spending = []

    for c in categories:
        spent = 0
        for t in c.ledger:
            if t['amount']<0:
                spent += abs(t['amount'])
        spending.append([c.name,spent])
    
    total_spending = 0
    for s in spending:
        total_spending += s[1]
    
    chart_data = []

    for i in spending:
        percent = i[1]/total_spending*100
        chart_data.append([i[0],percent//10*10])

    for r in range(100,-1,-10):
        chart+= f"\n{r:>3}|"
        for p in chart_data:
            if int(p[1]) >= r:
                chart+= f" o "
            else:
                chart+= f"   "
        chart+= " "
    chart += f"\n    {'-'* (len(chart_data)*3+1)}\n"
    

    longest_category = ""
    for w in chart_data:
        if len(w[0]) > len(longest_category):
            longest_category = w[0]
    
    for r in range(len(longest_category)):
        chart += f"    "
        for i in chart_data:

            if r < len(i[0]):
                chart += f" {i[0][r]} "
            else:
                chart += f"   "
        chart += f" \n"
    return chart[:-1]


# test code with data:
food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food, "\n")


food = Category("Food")
clothing = Category("Clothing")
auto = Category("Auto")

food.deposit(1000, "initial deposit")
food.withdraw(400, "groceries")
food.withdraw(250, "restaurants")

clothing.deposit(500, "initial deposit")
clothing.withdraw(150, "shoes")
clothing.withdraw(80, "shirts")

auto.deposit(300, "initial deposit")
auto.withdraw(120, "fuel")

categories = [food, clothing, auto]

print(create_spend_chart(categories))
