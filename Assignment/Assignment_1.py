# Salary Slip Calculator
Employee_name = input("Enter Employee Name:")
Basic_salary = float(input("Enter basic salary of employee:"))
Bonus_amount = float(input("Enter bonus amount of employee:"))
Tax_percentage = float(input("Enter tax percentage:"))

Gross_Salary = Basic_salary + Bonus_amount
Tax_amount = (Gross_Salary*Tax_percentage)/100
Net_Salary = Gross_Salary - Tax_amount

print("-----Salary Slip-----")
print("Employee name:", Employee_name)
print("Gross salary:", Gross_Salary)
print("Tax amount:", Tax_amount)
print("Net salary:", Net_Salary)