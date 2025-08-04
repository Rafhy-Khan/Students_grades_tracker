'Building a Student Grades Tracker'
"""it includes features like
1:storing names and grades of students in a csv file
2:view names and grades of every student
3:can get the average of all students
4:search for every student
5:exit"""

"we will approach this by creating a specific function for each feature"


import os
import csv
# defining csv file name in which we will store student's name and grades

FILENAME="grades.csv"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "grades.csv")



def setup_file():

    """doc_string
    this function takes no arguments
    it just create a file of name stored in "FILENAME" write two headers in it 
    then print a message of setup done in last"""
    
   

    with open(FILENAME,mode="w",newline='') as file:
        writer=csv.writer(file)
        writer.writerow(["Name","Grade"])
        print("setup is done")


def add_student():

    """doc_string
   add students into "grades.csv" file by taking name and grade of student
   from the user
    """
    try:
        name=input("enter the name:")
        grade=int(input("enter the grade(1-100):"))  # checks user enters an integer
        if grade<1 or grade>100:  # makie sure user enters the grade within the range(1-100)
            raise ValueError("please Enter Grade between (1-100)")
        
        with open(FILENAME,mode="a",newline='') as file:
            writer=csv.writer(file)
            writer.writerow([name,grade])
            print(f"{name}'s grades are successfully stored!/n")
    except ValueError as ve:
        print(ve)



def view_all_students():

    """doc_string
    Read all data from "grades.csv" file
    print name and grade of every student using loop"""

    try:
        with open(FILENAME,mode="r") as file:
            reader=csv.reader(file)

            for row in reader:
                print(f"{row[0]:<15} | {row[1]:>3}!!")
    except Exception as e:
        print(e)


def search_students():

    """doc_string
    Search for student's grade using name
    Takes student's name from the user
    Print the student's grade with name"""
    
    try:
        target_name=input("Enter the name:")
        found=False # after finding the name we will make it True
        with open(FILENAME,mode="r")as file:
            reader=csv.reader(file)
            for row in reader:
                if row[0].lower()==target_name.lower():
                    print(f"{row[0]}'s grade is {row[1]}")
                    found=True # if student name matches
                    break
            if not found: 
                print(f"sorry! {target_name}'s grade not found!")
    except Exception as  e:
        print(e)

def students_average():

    """doc_string
    find average of all student's grades and print the result
    """


    try:
        total=0
        count=0
        with open(FILENAME,mode="r") as file: #reading the csv file that we created above
            reader=csv.reader(file)
            next(reader)
            for row in reader:
                total+=int(row[1]) #add every student's grade in total
                count+=1 # how many student's grades are there
        if count>0:  # if it is zero then it means there is no data
            average=total/count
            print(f"Student's average is {average}")
        else:
            print("no students found for average")
    except Exception as e:
        print(e)


def main():

    """doc_string
    this is the main function 
    shows options of all functions to the user
    user will select thew option by entering its number
    every option has related function in it
    loop will continue as long as any of one consition is ture
    when conditon 5 becomes true then loop will be break
    """

    setup_file()
    while True:
     
        print("welcome to the student grades tracker system")
        print("1:add new student")
        print("2:view all students")
        print("3:search students")
        print("4:average grade of students")
        print("5:exit")

        choice=int(input("Enter the option by number(1-5):"))

        if choice==1:
            add_student()
        elif choice==2:
            view_all_students()
        elif choice==3:
            search_students()
        elif choice==4:
            students_average()
        elif choice==5: # this statement becomes true then loop will be break.
            print("Goodbye!!")
            break
        else:
            print("invalid number!,Please Enter the number(1-5)")



if __name__=="__main__": # it will only execute this main function we have manually run this file
   main()


    
        
        

        
    
                





        

        


