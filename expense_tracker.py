# Trying to build the expense tracker

from datetime import date
import csv
import json
from decimal import Decimal, InvalidOperation


def view_expenses():
    print(f"{symbl[1]*10} Your Expeneses are {symbl[1]*10}\n:")
    file_path = "Expense Record.json"
    try:
        with open(file_path, "r") as file:
            content = json.load(file)
            for index, i in enumerate(content, start=1):
                print(
                    f"{index}. {i['Category'].title()} - {'Blank' if i['Description']=='' else i['Description']} - {i['Amount']} - {i['Recording time']}"
                )
    except FileNotFoundError:
        print("File Not Found !")
    except Exception as e:
        print("Unexpected Error, Please try again !")


def add_expenses():
    while True:
        try:
            category_validation = ["food", "travel", "entertainment", "miscellaneous"]
            category = input(
                "Which category(food, travel, entertainment, or miscellaneous) did you spend the money:  "
            ).lower()
            if category not in category_validation:
                print("Category is not recoginised, Please try again !")
                continue
            description = input("Add any description or note or leave it blank:  ")
            while True:
                try:
                    amount = Decimal(input("Enter your spent amount: "))
                except (ValueError, InvalidOperation):
                    print(("Please enter numbers only !!!").title())
                    continue
                break

            recording_time = date.today()
            record = {
                "Category": category,
                "Description": description,
                "Amount": float(amount),
                "Recording time": str(recording_time),
            }

            file_path = "Expense Record.json"
            try:
                with open(file_path, "r") as file:
                    content = json.load(file)
            except FileNotFoundError:
                content = []
            content.append(record)
            with open(file_path, "w") as file:
                json.dump(content, file, indent=2)
            print("Your expense has been recorded !")
            break
        except FileExistsError:
            print("File already exists !")
            continue
        except KeyboardInterrupt:
            print("Program was interupted by the user, Please try again !")
            continue


def total_month_expenses():

    while True:
        try:
            Which_month = int(
                input(
                    "Which month of total expense do you want(1-12) or (0=main menu): "
                )
            )
            if Which_month > 12:
                print("Month cannot be lesser then 1 or greater then 12")
                continue
            if Which_month == 0:
                break
            file_path = "Expense Record.json"
            try:
                with open(file_path, "r") as file:
                    content = json.load(file)
                    total = 0
                    for i in content:
                        record_month = int(i["Recording time"].split("-")[1])
                        if record_month == Which_month:
                            total += i["Amount"]
                    print(f"{symbl[1]*10} Your Total Expeneses are {symbl[1]*10}")
                    print(total)
                    continue
            except Exception as e:
                print("Unexpected Error !")

        except ValueError:
            print("Please enter numbers only !")
            continue
        except KeyboardInterrupt:
            print("\nProgram was interupted by the User !")
            continue
        except Exception as e:
            print("Unexpected Error! Please try again")


def export_csv():
    file_path = "Expense Record.json"
    try:
        with open(file_path, "r") as file:
            content = json.load(file)
    except FileNotFoundError:
        print("NO expenses found!")
        return
    with open("expenses.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file, fieldnames=["Category", "Description", "Amount", "Recording time"]
        )
        writer.writeheader()
        writer.writerows(content)
        print("Expenses exported to the Expenses.csv !")


def exit_program():
    print("Thanks for choosing our services !!!")
    quit()


symbl = ("*", "#", "-")


def main():
    print(symbl[2] * 20, "Welcome to Expense Tracker", symbl[2] * 20)
    while True:
        try:
            action = int(
                input(
                    "\nWhat Do You Want To Do !\n1. Add Expenses\n2. View expense\n3. Total expenses for the month\n4. Export to CSV(Download)\n5. Exit\n--> "
                )
            )
        except ValueError:
            print((f"{symbl[0]*10} Please enter numbers only ! {symbl[0]*10}").title())
            continue
        except KeyboardInterrupt:
            print(
                (f"{symbl[0]*10} The program was interrupted ! {symbl[0]*10}").title()
            )
            continue
        except Exception as e:
            print((f"{symbl[0]*10} Unexpected Error ! {symbl[0]*10}").title())
            continue
        if action > 5 or action < 1:
            print(
                f"{symbl[0]*10} Number cannot be less then 1 or more then 5 {symbl[0]*10}"
            )
            continue
        elif action == 1:
            add_expenses()
        elif action == 2:
            view_expenses()
        elif action == 3:
            total_month_expenses()
        elif action == 4:
            export_csv()
        elif action == 5:
            exit_program()


if __name__ == "__main__":
    main()
