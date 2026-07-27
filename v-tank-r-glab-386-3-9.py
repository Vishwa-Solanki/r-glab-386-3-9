#**Guided Lab - 386.3.9 - Adding new column to existing DataFrame in Pandas**

# In this lab, you will explore different techniques for adding new columns to an existing Pandas DataFrame. You will work with a dataset to create new columns using constant values, calculations, conditional logic, and data from external sources.

# Through hands-on practice, you will learn how to transform and enrich datasets by deriving new information from existing data. These skills are essential for data analysis, reporting, and real-world data manipulation tasks.

# ##**Learning Objectives:**

# - By the end of this lab, learners will be able to add new columns to Panda Dataframe using several approaches.

# ## **Introduction:**
# In Pandas, a DataFrame represents a two-dimensional, heterogenous, tabular data structure with labeled rows and columns (axes). In simple words, it contains three components ― data, rows, columns.

# Let's discuss how to add new columns to the existing DataFrame in Pandas. There are multiple ways we can do this task.

# ==============================**Method #1: By using Dictionary and declaring a new list as a column.**==========================

# **Example 1.1:** ==============================

# Note that The length of your new list must match the total number of rows (or length of the index values) in the DataFrame; otherwise, it will show an error.
import pandas as pd

data = {
            'Name': ['Jane', 'Princi', 'James', 'Fadi'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'Score 1' : [56,86,77,45],
            'Score 2' : [50,96,60,30]
        }

# Convert the dictionary into DataFrame
df_data = pd.DataFrame(data)
print('------------------------------Before adding column------------------------------')
print(df_data)

# Declare a list that is to be converted into a column
address = ['NYC', 'NJ', 'CA', 'PA']

# Note: The length of your new list must match the total number of rows (or length of the index values) in the DataFrame.

# adding a address column to the dataframe
df_data['Address'] = address

print('------------------------------After adding column------------------------------')
# in this program the address column is added in hte last position
print(df_data)

# **Example: 1.2** ==============================

# - You can apply basic arithmetic operations such as addition, subtraction, multiplication, and division to Pandas DataFrame objects the same way you would with NumPy arrays:

# - The below example adds a new column based on a calculation of the existing column
# defining a dictionary containing Students data and their respective details
data = {
            'Name': ['Jane', 'Princi', 'James', 'Fadi'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'Score 1' : [56,86,77,45],
            'Score 2' : [50,96,60,30]
        }

# Convert the dictionary into DataFrame
df_data1 = pd.DataFrame(data)
print('------------------------------Before adding column------------------------------')
print(df_data1)
print('------------------------------After adding column------------------------------')
df_data1['Total_Score'] = df_data1['Score 1'] + df_data1['Score 2']
print(df_data1)

# **Example: 1.3** ==============================

data = {
            'Name': ['Jane', 'Princi', 'James', 'Fadi'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'Score 1' : [56,86,77,45],
            'Score 2' : [50,96,60,30]
        }

# Convert the dictionary into DataFrame
df_data3 = pd.DataFrame(data)
print('------------------------------Before adding column------------------------------')
print(df_data3)

print('------------------------------After adding column------------------------------')
df_data3['Total_Score'] = df_data3['Score 1'] + df_data3['Score 2']
df_data3['Total_Score_average'] = df_data3['Total_Score']/2
print(df_data3)

# **Example: 1.4** ==============================

# In the below example, we will rearrange columns and skip the height column.

data = {
            'Name': ['Jane', 'Princi', 'James', 'Fadi'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'Score 1' : [56,86,77,45],
            'Score 2' : [50,96,60,30]
       }

# Convert the dictionary into DataFrame
df_data4 = pd.DataFrame(data)
print('------------------------------Before adding column------------------------------')
print(df_data4)

print('------------------------------After adding column------------------------------')
df_data4['Total_Score'] = df_data4['Score 1'] + df_data4['Score 2']
print(df_data4)

# **Example 1.5** ==============================

# In this example, we will construct a Pandas DataFrame from a nested list and perform vectorized calculations to derive a new "Percentage" column. This demonstrates how to transform raw data into a structured format and apply mathematical operations across an entire dataset simultaneously.

# It means:
    # We are going to take a list of lists, turn it into a table (DataFrame), and calculate a new 'Percentage' column for every row all at once—without needing a loop.

# Note: 
# What is a Vector?
    # In programming and data science, a vector is just a one-dimensional list or array of numbers (or values) stored together in a single order.

    # Single Number (Scalar): 85

    # Vector: [85, 90, 78, 92]

    # In Pandas, a single column (a Series) or a NumPy 1D array is essentially a vector.

# What is Vectorization?
    # Normally, in plain Python, if you want to perform math on every item in a list, you have to write a for loop to process items one by one. 

    # Vectorization is the process of applying an operation to an entire sequence (vector) at once, relying on low-level, highly optimized C code under the hood instead of slow Python loops.

# What are Vectorized Calculations?
    # Vectorized calculations are the actual mathematical operations you perform directly on those entire arrays or Pandas columns at once.

    # Instead of looping, you simply write the math operation on the column itself.

    # Pandas automatically lines up every row and calculates all the percentages simultaneously across the whole column.

import pandas as pd

# creating and initializing a list
values = [
                ['Rohan', 455], 
                ['Elvish', 250], 
                ['John', 495],
                ['Sai', 400], 
                ['Eric', 350], 
                ['Adam', 450]
        ]

# creating a pandas dataframe
df_values = pd.DataFrame(values, columns=['Name', 'Marks'])

print('----------------------------Data frame before calculating percentage-----------------------------------')
print(df_values)

print('----------------------------Data frame with Percentage Column-----------------------------------')
# Creating new column Percentage derived from Univ_Marks
df_values['Percentage'] = (df_values['Marks']/500)*100
print(df_values)

# ==============================## **Method #2: By using DataFrame.insert() function**==========================

# It gives the freedom to add a column at any position we like, and not just at the end. It also provides different options for inserting the column values.
# - **Modifies In-Place:** insert() modifies the DataFrame in place. It does not return a new DataFrame; it directly changes the existing one.

# - **One Column at a Time:** insert() is designed to add a single column at a time. You cannot add multiple columns in a single insert() call.
# - **No Direct Chaining: **Due to its in-place modification, insert() is not typically used for method chaining in the same way assign() is.
# - **Handles Duplicates:** It raises a ValueError if the column name already exists, unless allow_duplicates=True is set (which is generally not recommended for clarity).

# ## **When to use insert():**

# - When you need to insert a column at a specific position (e.g., at the beginning or in the middle of existing columns).
# - When you want to modify the original DataFrame directly and don't need a new copy.
# - When you are adding a single column.

# **Example 2.1** ==============================

# In this example, we will convert a Python dictionary into a Pandas DataFrame and utilize the insert() method to add a new "Age" column at a specific index. This highlights how to structure labeled datasets and precisely control the placement of new data within an existing table.

# Define a dictionary containing Students data
data = {
            'Name': ['Jane', 'Princi', 'James', 'Fadi'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'Score 1' : [56,86,77,45],
            'Score 2' : [50,96,60,30]
        }

# Convert the dictionary into DataFrame
data_df = pd.DataFrame(data)

print('----------------------------Data frame before adding column using insert-----------------------------------')
print(data_df)

# Using DataFrame.insert() adding age column
print('----------------------------Data frame after Using DataFrame.insert()-----------------------------------')
updated_df = data_df.insert(2, "Age", [21, 23, 24, 21], True)

    # Syntax:
    # DataFrame.insert(loc, column, value, allow_duplicates=False)

# Note:
# is not loc for lable and iloc for integer?

        # In that context, it is 100% correct:
        # .loc[] = Label-based indexing (e.g., df.loc[0:3, 'Name'])
        # .iloc[] = Integer-based positional indexing (e.g., df.iloc[0:3, 0])

# So why does insert() use loc as an integer?
    # The confusion comes from two completely different things using the word loc in Pandas:

    # The .loc[] indexer (A Pandas method for searching/filtering):
        # This is what you were thinking of! It strictly works with labels (index names or column names).

    # The loc parameter inside insert() (Just a variable name for "Location"):

    # Inside the df.insert(loc, column, value) function, loc is just short for "location".

    # The creators of Pandas named this argument loc to mean "at which positional index integer do you want to place this new column?" OR ---? location

# ==============================## **Method #3: Using Dataframe.assign() function**==========================

# **Example 3.1** ==============================

# - **Returns a New DataFrame (Non-Inplace):** The assign() method returns a new DataFrame with the new column(s) added. It does not modify the original DataFrame in place. If you want to keep the changes, you must assign the result back to a variable (e.g., df = df.assign(...)). The concept of "non-inplace" means returning a new copy and "inplace" means modifying the original dataframe,---> the assign() 
# - **Method Chaining:** Because it returns a new DataFrame, assign() is excellent for method chaining. You can create multiple new columns or perform other DataFrame operations in a single, readable line.
# - **Creating Multiple Columns:** You can create multiple new columns simultaneously by passing multiple keyword arguments to assign().
# Referencing Other New Columns: In Python 3.6 and later, you can reference newly created or modified columns within the same assign() call. This allows for dependencies between the new columns.
# - **Using Callables (Lambda Functions):** assign() often uses lambda functions (or other callables) to define the new column's values based on existing columns in the DataFrame. This makes it very flexible for calculated columns.

# ## **When to use assign():**
# - When you want to create a new DataFrame without modifying the original.
# - When you are doing a series of transformations and want to use method chaining for readability.
# - When you need to create multiple new columns at once.
# - When the new column's values are derived from existing columns through calculations or logic.

# Define a dictionary containing Students data
data = {
            'Name': ['Jane', 'Princi', 'James', 'Fadi'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'Score 1' : [56,86,77,45],
            'Score 2' : [50,96,60,30]
        }

# Create a dataframe
df_data1 = pd.DataFrame(data)

print('----------------------------Data frame before adding column using insert-----------------------------------')
print(df_data1)

print('----------------------------after adding column-----------------------------------')
df_data1 = df_data1.assign(address = ['NYC', 'NJ', 'CA', 'PA'])
print(df_data1)


