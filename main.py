#handles the main flow of the program
import pandas as pd     #-->for loading the CSV file and work with a lot easier
import csv              #--> to work as a database
from datetime import datetime
from data_entry import get_amount,get_category,get_date,get_description 
import matplotlib.pyplot as plt

class CSV:
    CSV_FILE="finance_data.csv"
    COLOUMNS=["date","amount","category","description"]
    FORMAT="%d-%m-%Y"

    @classmethod #this means that the def below will have access to the class(CSV) itself but it won't have access to its instance 
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df=pd.DataFrame(columns= cls.COLOUMNS) #DataFrame is an object within pandas which allows us to access different rows / coloums from a CSV file
            #now to export the dataframe to a csv file
            df.to_csv(cls.CSV_FILE, index=False) #index =false --> not sorting by index or not indexing the dataframe


    #now to add some entries to the file
    @classmethod
    def add_entry(cls,date,amount,category,description):
        new_entry={
            "date":date,
            "amount":amount,
            "category":category,
            "description":description
        }
        with open(cls.CSV_FILE, "a",newline="") as csvfile: #here the csv file is opened in append mode and (it is called a context manager) stored in the variable csvfile which means after we are done with the code inside it this line of code will automatically handle closing the file and also helps in dealing with any memory leaks
            writer=csv.DictWriter(csvfile,fieldnames=cls.COLOUMNS) #it is a CSV writer --> it takes a dict and write it into the csv file
            writer.writerow(new_entry)
        print("entry added successfully")

    @classmethod
    def get_transactions(cls,start_date,end_date):  #give all the transactions within a date range
        df=pd.read_csv(cls.CSV_FILE)
        #now we convert all of the dates inside of the date coloumn to a datetime object so that we can use them to filter by different transactions
        df["date"]=pd.to_datetime(df["date"],format=CSV.FORMAT)
        start_date=datetime.strptime(start_date,CSV.FORMAT)
        end_date=datetime.strptime(end_date,CSV.FORMAT)
        #now we create a mask --> a mask is something we can apply to the different rows inside of a dataframe to see if we should select that row or not 
        mask=(df["date"]>= start_date) & (df["date"]<= end_date)  # here we use the bitwise and operator that is "&" and not "and" because  it is only used when working with dataframes or mask specifically
        # and what it does is that it applies it to every single row inside the dataframe and its going to filter the different elements 
        filtered_df=df.loc[mask] #this returns the new filtered dataframe  also loc means locating all the rows where the mask matches

        if filtered_df.empty:
            print("No transcations in the given date range ")
        else:
            print(f"Transactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}")
            print(filtered_df.to_string(index=False, formatters={"date": lambda x:x.strftime(CSV.FORMAT)})) #formatters --> can be used to specify to format any specific coloumn. so here we used the "date" coloumn name as the key and we put a function we want to apply to every single element inside the coloumn if we want to format it differently. also x means the datetime object which is converted to a string
            total_income=filtered_df[filtered_df["category"]=="income"]["amount"].sum() #here we are getting all of the rows in this df with category==income then, from all of those rows we are taking all of the values from the amount coloumn then we are going to sum it
            total_expense=filtered_df[filtered_df["category"]=="expense"]["amount"].sum() #here also same as total income 
            print("\nSummary : ")
            print(f"Total Income: Rs.{total_income:.2f}")  #".2f" is used to round the digit to 2 decimal points
            print(f"Total Expense: Rs.{total_expense:.2f}")
            print(f"Net Savings: Rs.{(total_income-total_expense):.2f}")

        return filtered_df
         


#now we write a function to call the functions in an order that we want (like the date,amount,catrogry, description in an an order) in order to collec our data
def add():
    CSV.initialize_csv()
    date=get_date("Enter the date of transaction in (dd-mm-yyyy) or enter for today's date: ", allow_default=True)
    amount=get_amount()
    category=get_category()
    description=get_description()
    CSV.add_entry(date,amount,category,description)

def plot_transactions(df):
    df.set_index('date',inplace=True)  #index is the way in which we locate and manipulate different rows and we also kinda want to sort by the date and find the correct information based on the date to create the plot.
    #now we form income and expense as 2 separate lines in the plot
    income_df=df[df["category"]=="Income"].resample("D").sum().reindex(df.index, fill_value=0)  #the resample is used to fill in all the additional rows i.e. all the date which are not given by us are filled in with 0 for plotting in the graph. the sum() is used to aggregate the the rows that have the same date and add their amounts together. then the reindex() is used for the the df to conform to this index and we fill in any missing values with 0 (fill_value=0)
    expense_df=df[df["category"]=="Expense"].resample("D").sum().reindex(df.index, fill_value=0) #same as income_df

    plt.figure(figsize=(10,5))
    plt.plot(income_df.index,income_df["amount"], label="Income",color="g") #the x-axis is index i.e. the date and y-axis is amount
    plt.plot(expense_df.index,expense_df["amount"], label="Expense",color="r")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Income and Expense over time")
    plt.legend()
    plt.grid(True)
    plt.show()


def main():
    while True:
        print("\n1. Add a new transcation")
        print("2. View transactions and summary within a date range")
        print("3. Exit")
        choice=input("enter you choice (1-3): ")

        if choice=="1":
            add()
        elif choice=="2":
            start_date=get_date("Enter the start date:(dd-mm-yyyy): ")
            end_date=get_date("Enter the end date:(dd-mm-yyyy): ")
            df=CSV.get_transactions(start_date,end_date)
            if input("Do you want to see a plot ?: (y/n) ").lower()=="y":
                plot_transactions(df)

        elif choice=="3":
            print("Exiting....")
            break #to break from the while loop
        else:
            print("Invalid input please enter a valid input (1-3)")

if __name__=="__main__":
    main()