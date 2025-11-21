# ------------------------------------------------------------------------------------------ #
# Title: Assignment06_Starter
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   Czehner, 11/19/25 Modified Script
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"


# Define the Data Variables and constants
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.


#Classes
class FileProcessor:
    """
    A collection of processing layer functions that work with Json files
    """

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        try:
            file = open(file_name, "r")
            student_data = json.load(file)
        except FileNotFoundError as e:
            print("File not found")
            print("Please check that the file exists and that it is in a json format.")
            print(e.__doc__)
            print(e.__str__())
        except Exception as e:
            print("There was a non-specific error when reading the file.", e)
            pass
        finally:
            if file.closed == False:
                file.close()

        return student_data

    @staticmethod
    def write_data_to_file(student_data: list, file_name: str):
        '''
        Writes student data to json files
        '''
        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=4)
        except TypeError as e:
            print("Please check the file is in a json format.")
        except Exception as e:
            print("There was a non-specific error when writing to the file.", e)
        finally:
            if not file.closed:
                file.close()
                print("Data written successfully to file.")

class IO:
    """
    A collection of processing layer functions that work with Json files
    """

    @staticmethod
    def input_menu_choice():
        # Present the menu of choices
        menu_selection = input("What would you like to do (1-4): ")
        return menu_selection

    @staticmethod
    def output_menu(menu: str):
        # Presents menu choices
        print(menu)

    @staticmethod
    def input_student_data(student_data: list):
        """
        Inputs from the user of the student data
        """
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            single_student_data = {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name}
            student_data.append(single_student_data)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
            return student_data

        except ValueError as e:
            print(e)  # Prints the custom message
            print("-- Technical Error Message -- ")
            print(e.__doc__)
            print(e.__str__())
        except Exception as e:
            print("Error: There was a problem with your entered data.")
            print("-- Technical Error Message -- ")
            print(e.__doc__)
            print(e.__str__())
        finally:
            pass


    @staticmethod
    def output_student_courses(student_data: list):
        """Prints out student courses and names"""
        print("-" * 50)
        for row in student_data:
            print(f'Student {row["FirstName"]} '
                  f'{row["LastName"]} is enrolled in {row["CourseName"]}')
        print("-" * 50)


def output_error_messages(message: str, error: Exception = None):
    """
    Prints out custom error message and raises an exception
    """
    print(message, end="\n\n")
    if error is not None:
        print("-- Technical Error Message -- ")
        print(error, error.__doc__, type(error), sep='\n')


# Main
students = FileProcessor.read_data_from_file(FILE_NAME, students)

# Present and Process the data
while True:

    # Present the menu of choices
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        students = IO.input_student_data(students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(students, FILE_NAME)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

print("Program Ended")