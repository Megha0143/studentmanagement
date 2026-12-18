
import mysql.connector


class Student:
    def __init__(self):
        try:
            self.con = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="student_db"
            )
            print("Db connected successfully.")
        except Exception as e:
            print("Connection failed:", e)
            self.con = None

    # insert
    def create(self, student_id,name,age,course,mark):
        if self.con is None:
            return


        try:
            cursor=self.con.cursor()

            query="insert into students(student_id,name,age,course,mark)values(%s,%s,%s,%s,%s)"
            data=(student_id,name,age,course,mark)
            cursor.execute(query,data)
            self.con.commit()
            print("Student added successfully!")

        except Exception:
            print("Failed to create student record")

        finally:
            cursor.close()

    #display
    def display(self):
        if self.con is None:
            return

        try:
            cursor = self.con.cursor()
            query = "select * from students"
            cursor.execute(query)
            records = cursor.fetchall()

            if records:
                for row in records:
                    print(row)
            else:
                print("No student records found.")

        except Exception:
            print("Failed to display student records")
        finally:
            cursor.close()

    # search
    def search(self,student_id):
        if self.con is None:
            return
        try:
            cursor=self.con.cursor()
            query="select * from students where student_id=%s"
            data=(student_id,)
            cursor.execute(query, data)
            record = cursor.fetchone()

            if record:
                print("Student Details:", record)
            else:
                print("Student not found.")

        except Exception:
            print("Failed to search student")

        finally:
            cursor.close()

    #update
    def update(self,student_id,mark):
        if self.con is None:
            return

        try:
            cursor=self.con.cursor()
            query="update students set mark=%s where student_id=%s"
            data=(mark, student_id)
            cursor.execute(query, data)
            self.con.commit()
            print("Number of records updated:", cursor.rowcount)

        except Exception:
            print("Failed to update student")

        finally:
            cursor.close()

    #delete
    def delete(self,student_id):
        if self.con is None:
            return
        try:
            cursor=self.con.cursor()
            query="delete from students where student_id=%s"
            data=(student_id,)
            cursor.execute(query, data)
            self.con.commit()

            if cursor.rowcount > 0:
                print("Student deleted successfully!")
            else:
                print("Student not found.")

        except Exception:
            print("Failed to delete student")

        finally:
            cursor.close()

    #stud above 80
    def above_80(self):
        if self.con is None:
            return
        try:
            cursor=self.con.cursor()
            query="select name,mark from students where mark > 80"
            cursor.execute(query)
            records = cursor.fetchall()

            if records:
                for row in records:
                    print("Name:",row[0],"Mark:",row[1])
            else:
                print("No students scored above 80.")

        except Exception:
            print("Failed to display records")

        finally:
            cursor.close()

    #count
    def course_count(self):
        if self.con is None:
            return
        try:
            cursor=self.con.cursor()
            query="select course,count(*) from students group by course"
            cursor.execute(query)
            records=cursor.fetchall()

            for row in records:
                print("Course:",row[0], "Count:",row[1])

        except Exception:
            print("Failed to count students")

        finally:
            cursor.close()

    #second highest distinct mark
    def second_highest(self):
        if self.con is None:
            return
        try:
            cursor=self.con.cursor()
            query="""
            select distinct mark
            from students
            order by mark desc
            limit 1 offset 1
            """
            cursor.execute(query)
            record = cursor.fetchone()

            if record:
                print("Second highest mark:",record[0])
            else:
                print("Second highest mark does not exist.")

        except Exception:
            print("Failed to find second highest mark")

        finally:
            cursor.close()

    #close
    def close(self):

        if self.con is not None and self.con.is_connected():
            self.con.close()
            print("Database connection closed.")

s=Student()
while True:

            print("\n==STUDENT MANAGEMENT SYSTEM ==")
            print("1.Insert")
            print("2.Display all Students")
            print("3.Search Student")
            print("4.Update Student mark")
            print("5.Delete Student")
            print("6.Students Scored Above 80")
            print("7.Count Students in each course")
            print("8.Second Highest Mark")
            print("9.Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:

                sid = int(input("Enter Student ID: "))
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                course = input("Enter Course: ")
                mark = int(input("Enter Mark: "))

                s.create(sid, name, age, course, mark)

            elif choice == 2:

                s.display()

            elif choice == 3:

                sid = int(input("Enter Student ID: "))

                s.search(sid)

            elif choice == 4:

                sid = int(input("Enter Student ID: "))
                mark = int(input("Enter New Mark: "))

                s.update(sid, mark)

            elif choice == 5:

                sid = int(input("Enter Student ID: "))

                s.delete(sid)

            elif choice == 6:

               s.above_80()

            elif choice == 7:

                s.course_count()

            elif choice == 8:

                s.second_highest()

            elif choice == 9:

                print("Exiting Student Management System...")
                break

            else:

                print("Invalid choice! Try again.")
s.close()
