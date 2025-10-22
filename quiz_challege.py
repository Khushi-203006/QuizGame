import mysql.connector as msc
import random

mydb = msc.connect(
    host = "localhost",
    user = "root",
    password = "khushi",
    database = "quiz_db"
    )

cursor = mydb.cursor()

cursor.execute("Select * from question")
question = cursor.fetchall()

score = 0

while True:
    print("\n--------QUIZ CHALLENGE--------\n")
    print("What you want?\n")
    print("1. Play quiz")
    print("2. Add question")
    print("3. Show all questions\n")
    ch = int(input("Enter choice? "))


    #--------------PLAY QUIZ----------------------
    if(ch==1):
        '''
random.sample(population,k) - return new list of k randomly from population where it cannot exist twice

'''
        selected_question = random.sample(question, min(5, len(question)))
        
        for i, q in enumerate(selected_question, start=1):
            print(f"Q{q[i]}: {q[1]}")
            print(f"1. {q[2]}")
            print(f"2. {q[3]}")
            print(f"3. {q[4]}")
            print(f"4. {q[5]}")

            try:
                ans = int(input("Your answer(1-4): "))
                if ans == q[6]:
                    print("✅ correct asnwer!\n")
                    score+=1
                else:
                    print(f"❌ Wrong! Correct Answer: {q[q[6]+1]}\n")
            except:
                print("⚠️ Invalid input! skip...\n")

        print("-----QUIZ OVER-----")
        print(f"Your Final Score: {score} / {len(question)}")


    #--------------ADD QUESTION----------------------
    elif(ch==2):
        q_text = input("Enter the question: ")
        opt1 = input("Option1: ")
        opt2 = input("Option2: ")
        opt3 = input("Option3: ")
        opt4 = input("Option4: ")
        correct = int(input("Enter correct option number(1-4): "))

        sql = "Insert into question (question,option1,option2,option3,option4,answer) values (%s,%s,%s,%s,%s,%s)"
        val = (q_text,opt1,opt2,opt3,opt4,correct)
        cursor.execute(sql,val)
        mydb.commit()
        print("✅ Question added successfully!")

    #---------------------questions--------------
    elif ch == 3:
        cursor.execute("SELECT * FROM question")
        questions = cursor.fetchall()

        print("\n----- ALL QUESTIONS IN DATABASE -----")
        for q in questions:
                print(f"Q{q[0]}: {q[1]}")
                print(f"1. {q[2]}")
                print(f"2. {q[3]}")
                print(f"3. {q[4]}")
                print(f"4. {q[5]}")
                print(f"Correct answer: {q[q[6]+1]}")
        print("-------------------------------------")

    #-------wrong input--------
    else:
        print("⚠️ Invalid choice!")

    #---------Conitnue??---------
    ch = input("Do you want to continue (yes/no)? ")
    if ch.lower() != "yes":
        break
    
cursor.close()
mydb.close()

















                  
