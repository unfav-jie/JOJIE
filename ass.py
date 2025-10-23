print("=======================================================")
print("           🐍INTERACTIVE PYTHON TUTORIAL               ")
print("=======================================================")


print(" 📗 PRELIMS LESSON ")
print("1. INTRODUCTION ")
print("2. What is Programming ")
print("3. Python Print Syntax ")
print("4. Python Comments ")
print("5. Variables and Data Types ")
print("6. Arithmetic Operators ")

print(" 📘MIDTERM LESSON ")
print("7. Input Function ")
print("8. f-String ")
print("9. Conditional Statement ")

print(" 📕FINAL LESSON ")
print("10. Looping ")
print("0. Exit ")
while True:
    choices = int(input("Enter your Choice. (0-10) :"))
    if choices ==0:
        break #exit if the loop is entered 0
    if choices ==1:
        print ("INTRODUCTION")
        print ("Python is a versatile, high-level, and beginner-friendly programming language")
        print ("used for a wide range of applications ")
        print ("like web development, data science, and automation.")
        print ("It is known for its readable syntax ")
        print ("that emphasizes simplicity and allows for rapid development. ")
        print ("EXAM:")
        print ("Hello, World")
    elif choices==2:
        print ("What is Programming")
        print ("Programming is the process of writing instructions, called code,")
        print ("that tell a computer what to do to solve a problem or perform a task.")
        print ("It involves designing and implementing algorithms, ")
        print ("which are step-by-step procedures, using a specific programming language. ")
        print ("This code allows people to create software, applications, websites,")
        print ("and systems that enable the technology we use every day,")
        print ("from mobile apps to complex business software.")
    elif choices ==3:
        print ("Print syntax is the specific set of rules used to instruct a program to display output, ")
        print (" which varies depending on the programming language.")
        print ("EXAMPLE:")
        print ("Hello", "world", sep="-")
    elif choices ==4:
        print("Python Comments ")
        print ("Comments are used to explain sections of code,")
        print ("clarify complex logic, or describe the purpose of variables, functions,or classes.")
        print (" This makes the code easier to understand for both the original author")
        print ("(when revisiting the code later) and other developers.")
    elif choices ==5:
        print ("Variables and Data Types")
        print ("Variables are named containers for storing data, while data types")
        print ("are categories that define the kind of data a variable can hold")
        print ("and what operations can be performed on it.")
        print ("For example, a variable named age could be an integer data type")
        print ("to store a whole number, or a variable named name")
        print ("could be a string data type to store text. ")
    elif choices ==6:
        print ("Arithmetic Operators")
        print ("Python supports arithemetic operators")
        print ("like + (add), - (subtract), * (multiply), / (divide)")
        print ("// (floor division), % (modulus), and ** (exponentiation).")
    elif choices ==7:
        print ("Input Function")
        print("An 'input function' in programming, particularly in languages like Python,")
        print(" is a built-in function that allows a program to receive data from a user during its execution.")
        print(" It facilitates interaction by prompting the user to enter information, which the program can then process.")

        name = input ("Enter your name:")
        print ("Hello," + name + "!")
        age_str = input ("Enter your age:")
        age =int(age_str)## converter the string to an integer
        print ("You are",age,"Years old.")
    elif choices ==8:
        print ("f-String")
        print("F-strings, or formatted string literals,")
        print( " are a feature introduced in Python 3.6 that provide a concise and efficient way to embed expressions inside string literals.")
        print( " They offer a more readable and often faster alternative to")
        print(" older string formatting methods like the % operator or the str.format() method.")
        txt = f"the price is 49 dollars"
        print (txt)
    elif choices ==9:
        print("Conditional Statement ")
        print("In Python, a conditional statement is a control structure that allows a program,")
        print(" to execute different blocks of code based on the evaluation of a Boolean expression ")
        print("(a condition that evaluates to either True or False).")
        print(" These statements enable decision-making within a program, controlling the flow of execution. ")
        grades=int(input("Enter your grades:"))
        if grades >= 90:
            print ("Grade: EXCELLENT")
        elif grades >=80:
            print ("Grade: VERY GOOD")
        elif grades >=75:
            print ("Grade: PASSED")
        elif grades >=60:
            print ("Grade: FAILED")
        else:
            print ("Grade: D")
    elif choices ==10:
        print ("Looping in Python programming refers to the repeated execution of a block of code.")
        print ("This repetition continues until a specified condition is met or ")
        print ("or each item in a sequence. ")
        print ("Loops are fundamental control flow statements that enable efficient and")
        print ("concise code by avoiding redundant code writing.")

        print ("Example of a for Loop")
        for i in range (1,6):
            print (f"  Counting: {i}")

            print ("Example of a while loop:")
            count = 1
            while count <= 5:
                print (f"  Counting: {count}")
                count += 1
