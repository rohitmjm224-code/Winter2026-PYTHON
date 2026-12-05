# Learning DataTypes in Python
# 7 DataTypes

# 1.Text datatype1
# String
customer_name = "Rohit"
print("Customer name is", customer_name)
print("Customer datatype is", type(customer_name))  # here we use type function for identifying the types of datatype. 


# 2.Numeric datatype
# 2.1 Integer datatype
rating = 7
order_quantity = 18
print("rating datatype is", type(rating))
print("order_quantity datatype is", type(order_quantity))

# 2.2 Decimal datatype
order_amount = 4518.7
print("order_amount datatype is", type(order_amount))

# 2.3 Complex datatype
a = 3 + 7j
print(type(a))


# 3. Boolean datatype - True/False
is_paid = True
print(is_paid, type(is_paid))


# 4.Sequence
# 4.1 List - Mutable datatype
cities = ["New Delhi", "Mumbai", "Kolkata", "Chennai"]
print(cities)
print(type(cities))

# 4.2 Tuple - Immutable datatype
dimensions = (2004, 2025)
print(dimensions)
print(type(dimensions))

# 4.3 Range - Immutable datatype
num = range(7)  # If not mentioned the it always start counting from 0
print(num)
print(list(num))
print(type(num))
# Ex:
days = range(1, 31) # 30 days
print(list(days))


# 5. Dictionary - Mutable datatype
employee = {
    "Name" : "Newton",
    "Company" : "Photon",
    "Salary" : 9.81
}
print(employee)
print(type(employee))


# 6.1 Set - Mutable
number = {1, 2, 2, 3, 4, 5}
print(number)
print(type(number))

# 6.2 Frozenset - Immutable
numbers = frozenset([1, 2, 2, 3, 4, 5])
print(numbers)
print(type(numbers))


# 7. None Type - No value
remarks = None
print(remarks)
print(type(remarks))