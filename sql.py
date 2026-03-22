import mysql.connector
conn = mysql.connector.connect(
    user="root",
    password="Sunil@7577",   
    host="localhost",
    port=3306,         
    database="gietu"        
)

if conn.is_connected():
  print("Connected to MySQL successfully!")
  cursor = conn.cursor()
  cursor.execute("SHOW DATABASES")
  for db in cursor:
       print("Database:", db)
cursor.close()
conn.close()
    
    #Display employees whose salary is between 15000 and 30000.

cursor.execute("SELECT * FROM giet WHERE salary BETWEEN 15000 AND 30000")
for row in cursor.fetchall():
        print(row)
cursor.close()
    
   # Show employees who are not from 'delhi'
cursor.execute( "SELECT * FROM giet where address != 'delhi' ")
for row in cursor.fetchall():
        print(row)
cursor.close()

    #Find employees whose design is not 'teacher'
cursor.execute("SELECT * FROM giet WHERE desig != 'teacher'")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Display employees whose name is either 'aman' OR 'naman'
cursor.execute("SELECT * FROM giet WHERE name IN ('aman', 'naman')")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Show employees whose name contains at least two 'a' characters.
cursor.execute("SELECT * FROM giet WHERE name LIKE '%a%a%'")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Display employees whose name has exactly 5 characters.
cursor.execute("SELECT * FROM giet WHERE LENGTH(name) = 5")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Find employees whose address starts with 'r'
cursor.execute("SELECT * FROM giet WHERE address LIKE 'r%'")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Display the top 3 highest paid employees.
cursor.execute("SELECT * FROM giet ORDER BY salary DESC LIMIT 3")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Show the employee with the lowest salary.
cursor.execute("SELECT * FROM giet WHERE salary = (SELECT MIN(salary) FROM giet)")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Find the total salary of all male employees.
cursor.execute("SELECT SUM(salary) FROM giet WHERE gender = 'male'")
total_salary = cursor.fetchone()[0]
print("Total salary of male employees:", total_salary)
cursor.close()

#Find the average salary of female employees.
cursor.execute("SELECT AVG(salary) FROM giet WHERE gender = 'female'")
average_salary = cursor.fetchone()[0]
print("Average salary of female employees:", average_salary)
cursor.close()

#Count employees whose salary is greater than 20000.
cursor.execute("SELECT COUNT(*) FROM giet WHERE salary > 20000")
count = cursor.fetchone()[0]
print("Number of employees with salary greater than 20000:", count)
cursor.close()

#Count number of employees in each designation.
cursor.execute("SELECT desig, COUNT(*) FROM giet GROUP BY desig")
for row in cursor.fetchall():
    print("Designation:", row[0], "Count:", row[1])
cursor.close()

#Find the average salary for each gender.
cursor.execute("SELECT gender, AVG(salary) FROM giet GROUP BY gender")
for row in cursor.fetchall():
    print("Gender:", row[0], "Average Salary:", row[1])
cursor.close()

#Display the total salary for each city (address).
cursor.execute("SELECT address, SUM(salary) FROM giet GROUP BY address")
for row in cursor.fetchall():
    print("City:", row[0], "Total Salary:", row[1])
cursor.close()

#Show designations where the average salary is greater than 20000.
cursor.execute("SELECT desig FROM giet GROUP BY desig HAVING AVG(salary) > 20000")
for row in cursor.fetchall():
    print("Designation:", row[0])
cursor.close()

#Display cities having more than 1 employee.
cursor.execute("SELECT address FROM giet GROUP BY address HAVING COUNT(*) > 1")
for row in cursor.fetchall():
    print("City:", row[0])
cursor.close()

#Find employees who earn more than the average salary.
cursor.execute("SELECT * FROM giet WHERE salary > (SELECT AVG(salary) FROM giet)")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Display employees who have the maximum salary.
cursor.execute("SELECT * FROM giet WHERE salary = (SELECT MAX(salary) FROM giet)")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Find employees whose salary is equal to the minimum salary.
cursor.execute("SELECT * FROM giet WHERE salary = (SELECT MIN(salary) FROM giet)")
for row in cursor.fetchall():
    print(row)
cursor.close()