# String Methods - Tools to cleaning and modifying the text, used to cleaning and formatting the data. 
# Important for Data Analysis


text1 = "    hello World     "
print("Original Text:", text1)

# Removing Spaces:
print("Remove Spaces:", text1.strip())

# Capitalize the text:
print("Capital Letter:", text1.upper().strip())

# Proper Case:
print("Proper Letter:", text1.title().strip())

# Lower Case:
print("Small Letter:", text1.lower().strip())

# Word Replacing:
print("replace 'hello' with 'hey':",text1.replace("hello","hey").strip())
