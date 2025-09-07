# Exercise 0: Example
#
# This is a practice exercise to familiarize you with basic Python data structures.
#
# Create a list called `example_list` and append three elements to it. Print each element using a loop.
#
# Requirements:
# - The list should contain any three elements of your choice.
# - Use a loop to print each element.

def example_list_function():
  example_list = ['element1', 'element2', 'element3']
  for element in example_list:
      print(element)

# Call the function and print each element
example_list_function()



# Exercise 1: List and Indexing
#
# Create a list named students containing at least three student names (strings).
# Assign the second student’s name to a variable named first_student.
# Assign the last student’s name to a variable named last_student.

def manage_students():
    # your code here
     # Step 1: Create a list of student names
    students = ['Alice', 'Bob', 'Charlie']  # A list with at least three students

    # Step 2: Assign the second student's name to first_student
    first_student = students[1]  # Index 1 is the second element in the list

    # Step 3: Assign the last student's name to last_student
    last_student = students[-1]  # Index -1 refers to the last element

    # Step 4: Return both variables in a tuple or dictionary
    return first_student, last_student  # Can also use {'first': first_student, 'last': last_student}


# Call the function and print the result
print('Exercise 1:', manage_students())



# Exercise 2: Loop and String Concatenation
#
# Create a tuple named foods containing the same number of foods (strings) as there are names in the students list.
# Create a variable named meal and assign an empty string to it.
# Use a for loop to iterate over the strings in foods and append each string to meal.

def combine_foods():
    # your code here
    students = ['Alice', 'Bob', 'Charlie']  # Example student list
    foods = ('Pizza', 'Burger', 'Salad')    # Tuple with same number of items as students
    
    meal = ''  # Start with an empty string
    
    for food in foods:
        meal += food + ' '  # Append each food plus a space
    
    return meal.strip()  # Remove trailing space


# Call the function and print the result
print('Exercise 2:', combine_foods())



# Exercise 3: Slicing Tuples
#
# Using the slice operator, assign a new tuple containing only the last two food strings in the foods to a variable named last_two_foods.

def slice_foods():
    # your code here
    foods = ('pizza', 'burger', 'sushi', 'pasta')  # example tuple
    last_two_foods = foods[-2:]  # slice to get the last two elements
    return last_two_foods

# Call the function and print the result
print('Exercise 3:', slice_foods())



# Exercise 4: Dictionaries and String Formatting
#
# Create a dictionary named home_town containing the keys of city, state, and population.
# Using the home_town dictionary, assign to a variable named home_town_message a string with this format: “I was born in <city>, <state> - population of <population>”

def hometown_info():
    # your code here
    # Create the dictionary
    home_town = {
        "city": "Miami",
        "state": "Florida",
        "population": 470000
    }
    
    # Format the message using f-string
    home_town_message = f"I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}"
    
    return home_town_message

# Call the function and print the result
print('Exercise 4:', hometown_info())



# Exercise 5: Iterating Over Dictionary Items
#
# Define an empty list named home_town_items.
# Use a for loop to iterate over the key: value pairs in the home_town dictionary and append a string with the following format to home_town_items: "<key> = <value>"

def list_home_town_items():
    # your code here
    home_town = {
        "city": "Miami",
        "state": "Florida",
        "population": 470914
        }
    
    def list_home_town_items():
        home_town_items = []  # Empty list
        for key, value in home_town.items():
            home_town_items.append(f"{key} = {value}")  # Format string and append
            return home_town_items

# Call the function and print the result
print('Exercise 5:', list_home_town_items())