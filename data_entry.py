#for collecting data from user like user input
#so that i have a place where i can write all of the functions related to getting information from user

from datetime import datetime

date_format= "%d-%m-%Y"
CATEGORIES={"I":"Income","E":"Expense"}


def get_date(prompt,allow_default=False):  #prompt-->is what we are going to ask the user to input before they give us the date because we can be getting the date for multiple different places and we may be asking the date for different reasons. allow_default--> tells us if we should have a default value of today's date i.e. to just hit enter and by default it will select the current date 
     date_str=input(prompt)
     if allow_default and not date_str:    #if the user didnt input the date(not date_str) we will take today's date
          return datetime.today().strftime(date_format)  #it is a format to specify the date 
     try:
          valid_date=datetime.strptime(date_str,date_format)
          return valid_date.strftime(date_format)  #cleans up the data that the user types in and gives it us in the format that the user needs
     except ValueError:
          print("Invalid date format. pls enter the date in the dd-mm-yy format")
          return get_date(prompt,allow_default)  #this makes it a recurvsive function so the valueerror shows up we can type in the correct way again
     

def get_amount():
     try:
          amount=float(input("Enter the amount: "))
          if amount<=0:
               raise ValueError("Amount should be a non-negative, non-zero value ")
          return amount
     except ValueError as e:
          print(e)
          return get_amount()

def get_category():
     category=input("Enter the category ('I' for Income, 'E' for Expense): ").upper()
     if category in CATEGORIES:
          return CATEGORIES[category]
     else:
          print("Invalid category. Please enter 'I' for Income, 'E' for Expense")
          return get_category()

def get_description():
     return input("Enter a description (optional): ")
