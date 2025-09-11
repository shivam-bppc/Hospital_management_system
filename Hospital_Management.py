import pymysql as x
a=input('Enter MySQL username: ')
b=input('Enter MySQL passwd: ')
covid=x.connect(host='localhost',user=a,passwd=b)

cur=covid.cursor()

create_database=("create database if not exists COVID_MANAGEMENT;")
cur.execute(create_database)

use_database=('use COVID_MANAGEMENT')
cur.execute(use_database)

create_admin_details=("create table if not exists admin_details(Admin_sno int(5) not null,\
                      Admin_name varchar(30) primary key not null,\
                      Gender char(6),\
                      age int(3) not null);")

create_table_adminpass=("create table if not exists adminpass(Admin_name varchar(30) not null primary key,\
                        admin_passwd varchar(20) not null);")

create_table_patient=("create table if not exists patient(Patient_name varchar(30) not null primary key,\
                      gender char(6) not null,\
                      date_of_first_symp date not null ,\
                      emergency_contact int(10));")

create_table_staff=("create table if not exists staff(staff_name varchar(30) not null primary key,\
                    Gender char(6),\
                    age int(3) not null,\
                    post varchar(40) not null,\
                    salary int(10));")

create_table_pat_staff=("create table if not exists pat_staff(Patient_name char(10) not null primary key,\
                        Staff_name char(6) not null);")

create_appointment=("create table if not exists appointment(Patient_name char(20) not null primary key,\
                     gender char(6) not null,\
                     appointment_date date not null,\
                     contact_info int not null)")

# ADD BLOOD GROUP

cur.execute(create_admin_details)
cur.execute(create_table_adminpass)
cur.execute(create_table_patient)
cur.execute(create_table_staff)
cur.execute(create_table_pat_staff)
cur.execute(create_appointment)

def input_pats():
    h=cur.execute("select * from patient")
    if h==0:
        cur.execute("insert into patient values('Kanav','male','2019/12/23','243793832');")
        cur.execute("insert into patient values('Shivam','male','2020/3/12','238749834');")
        cur.execute("insert into patient values('pritwiraj','male','2021/4/14','357942098');")
        cur.execute("insert into patient values('ria','female','2020/09/08','467368924');")
        cur.execute("insert into patient values('ruhi','female','2021/03/09','235678901');")
        covid.commit()
    else:
        print()

input_pats()

def symp_test():
    a=0
    symp_1=input('Dry cough?(y/n): ')
    if symp_1 in "yY":
        a=a+1        
    symp_2=input('Sneeze?(y/n): ')
    if symp_2 in "yY":
        a=a+1
    symp_3=input('body pain?(y/n): ')
    if symp_3 in "yY":
        a=a+1
    symp_4=input('Weakness?(y/n): ')
    if symp_4 in "yY":
        a=a+1
    while True:
        try:
            symp_5 = float(input("Temperature in Fahrenheit: "))
            break  # If the conversion is successful, exit the loop
        except ValueError:
            print("Invalid input. Please enter a valid temperature value.")
    if symp_5>=99.0:
        a=a+1
    if symp_1=='y' and symp_2=='y' and symp_3=='y' and symp_4=='y' and symp_5>=99.0:
        print('You are a covid patient now.')
        pat_name=input('Please enter your name: ')
        pat_gen=input('Please enter your gender: ')
        pat_firstsymp=input('Please enter the date of first symptom(YYYY/MM/DD): ')
        pat_cont=input('Please enter you emergency contact number: ')
        insert_symp=("insert into patient values('"+pat_name+"','"+pat_gen+"','"+pat_firstsymp+"','"+pat_cont+"');")
        cur.execute(insert_symp)
        covid.commit()
        print('PATIENT ADDED!!')
    elif 5>a>=3:
        print('You might have covid.')
        pat_name=input('Please enter your name: ')
        pat_gen=input('Please enter your gender: ')
        pat_cont=input('Please enter you contact number: ')
        pat_appdate=input('Please input the appointment date(YYYY/MM/DD): ')
        insert_appointment=("insert into appointment values('"+pat_name+"','"+pat_gen+"','"+pat_appdate+"','"+pat_cont+"');")
        cur.execute(insert_appointment)
        covid.commit()
        print('APPOINTMENT SET!!')
    else:
        print("You are not covid positive")
        

def admin_input(count):
    admin_name=input("Username: ")
    admin_sno=str(count+1)
    admin_gender=input('Enter Gender: ')
    admin_age=input('Enter age: ')
    admin_pass=input("Password: ")
    insert_admindet=("insert into admin_details values('"+admin_sno+"','"+admin_name+"','"+admin_gender+"','"+admin_age+"');")
    cur.execute(insert_admindet)
    insert_adminpass=("insert into adminpass values('"+admin_name+"','"+admin_pass+"');")
    cur.execute(insert_adminpass)
    covid.commit()
    print('ADMIN ADDED!!')


def admin_menu():
    c='y'
    while c=='y' or c=='Y':
        print("1.Add/Remove admin")
        print("2.Patient")
        print("3.Staff")
        print("4.Patient-Staff")
        print("5.Exit")
        val=int(input('Enter choice: '))
        if val==1:
            print("Existing admins are:")
            cur.execute('select * from admin_details;')
            for i in cur:
                Admin_sno,Admin_name,Gender,age=i
                if i[1] in user2:
                    print(i)
            print()
            print()            
            print("1. Add admin")
            print("2. Remove admin id")
            print("3. Exit")
            choice=int(input("Enter your choice: "))

            if choice==1:
                count=cur.execute("select * from admin_details;")
                admin_input(count)

            elif choice==2:
                del_input=input('Whose id do you want to remove: ')
                delete=("delete from admin_details where admin_name='"+del_input+"';")
                dele=("delete from adminpass where admin_name='"+del_input+"';")
                cur.execute(delete)
                cur.execute(dele)
                covid.commit()
                print('ADMIN DELETED!!')
            else:
                print()

        elif val==2:
            print("1. Add Patient")
            print("2. Remove patient")
            print("3. View patient list")
            print("4. Exit")
            choice=int(input("Enter choice: "))
            if choice == 1:
                pat_name=input('Please enter patient name: ')
                pat_gen=input('Please enter patient gender: ')
                pat_firstsymp=input('Please enter the date of first symptom(YYYY/MM/DD): ')
                pat_cont=input("Please enter patient's emergency contact number: ")
                insert_symp=("insert into patient values('"+pat_name+"','"+pat_gen+"','"+pat_firstsymp+"','"+pat_cont+"');")
                cur.execute(insert_symp)
                covid.commit()
                print('PATIENT ADDED')
            elif choice == 2:
                del_pat=input("Enter the name of the patient to be deleted: ")
                delete=("delete from patient where Patient_name='"+del_pat+"';")
                delete1=("delete from pat_staff where Patient_name='"+del_pat+"';")
                cur.execute(delete1)
                cur.execute(delete)
                covid.commit()
                print('PATIENT DELETED')
            elif choice == 3:
                patcount=cur.execute("select * from patient;")
                for i in cur:
                    Patient_name,gender,date_of_first_symp,emergency_contact=i
                    print(i)
        elif val==3:
            print("1. Add staff")
            print("2. Delete staff")
            print("3. Update staff info")
            print("4. Exit")
            choice=int(input("Enter your choice: "))
            if choice==1:
                staf_name=input("Enter the name of the new staff: ")
                staf_age=input("Enter staff age: ")
                staf_gender=input("Enter the gender: ")
                staf_post=input("Enter the post: ")
                staf_sal=input("Enter salary: ")
                staf_new=("insert into staff values('"+staf_name+"','"+staf_gender+"','"+staf_age+"','"+staf_post+"','"+staf_sal+"');")
                cur.execute(staf_new)
                covid.commit()
                print('STAFF ADDED!!')
                
            elif choice==2:
                staf_name=input("Enter the name of the staff you want to delete: ")
                del_staf=("delete from staff where staff_name='"+staf_name+"';")
                cur.execute(del_staf)
                covid.commit()
                print('STAFF DELETED')
            elif choice==3:
                print("1. Update staff post")
                print("2. update staff sal")
                print("3. Exit")
                c=int(input("Enter your choice: "))
                if c==1:
                    staf_name=input("Whose post do you want to change: ")
                    new_post=input("Enter the new post: ")
                    update_staf=("update table staff set post='"+new_post+"' where staff_name='"+staf_name+"';")
                    cur.execute(update_staf)
                    covid.commit()
                    print('STAFF UPDATED')

                elif c==2:
                    print("1. Change salary of all")
                    print("2. Change salary of one")
                    print("3. Exit")
                    opt=int(input("Enter your choice"))
                    if opt==1:
                        print("1. Increase salary")
                        print("2. Decrease salary")
                        print("3. Exit")
                        chn=int(input("Enter your choice: "))
                        if chn==1:
                            incr=int(input("Enter the per cantage you want to increase: "))
                            updt=("update table staff set salary=salary+"+incr+"*salary/100;")
                            cur.execute(updt)
                            covid.commit()
                            print('SALARY UPDATED')
                        
                        elif chn==2:
                            decr=int(input("Enter the per cantage you want to decrease: "))
                            updt=("update table staff set salary=salary-"+decr+"*salary/100;")
                            cur.execute(updt)
                            covid.commit()
                            print('SALARY UPDATED')

                        else:
                            print()
                            
                    elif opt==2:
                        name=input("Whose salary do you want to change: ")
                        new=int(input("Enter new salary: "))
                        updt=("update table staff set salary='"+new+"' where staff_name='"+name+"';")
                        cur.execute(updt)
                        covid.commit()
                        
                    else:
                        print()

                else:
                    print()

            else:
                print()

        elif val==4:
            print("1. Add to Staff-Patntient")
            print("2. Delete record")
            print("3. Update record")
            print("4. Exit")
            choice=int(input("Enter your choice: "))
            if choice==1:
                staff=input("Enter staff name: ")
                pat=input("Enter patient name: ")
                insert=("insert into pat_staff values('"+pat+"','"+staff+"')")
                cur.execute(insert)
                covid.commit()
            elif choice==2:
                staf=input("Enter the name of staff you eant to delete: ")
                delete=("delete from pat_staff where staff_name='"+staf+"';")
                delete1=("delete from patient where Staff_name='"+staf+"';")
                cur.execute(delete)
                covid.commit()
                
            elif choice==3:
                pat=input("Enter the name of patient whose info you want to change: ")
                staff=input("Enter the name of new staff: ")
                updt=("Update pat_staff set staff_name='"+staff+"' where pat_name='"+pat+"';")
                cur.execute(updt)
                covid.commit()
                
            else:
                print()
        else:
            print()

        c=input("Do you still want to continue in the admin section?(y/n): ")
                
def admin():
    count=cur.execute("select * from adminpass;")
    if count==0:
        print('create new admin id as no id exists')
        admin_input(count)
        
    else:
        pas=input("Enter password: ")
        count=cur.execute("select * from adminpass;")
        global user2
        user1=[]
        user2=[]
        for i in cur:
            for j in range(0,count):
                username,password=i
                user1.append(i[1])
                user2.append(i[0])
                user2.append(i[1])
        if pas in user1:
            print('correct')
            admin_menu()
        elif pas != password:
            print('incorrect password')
        """
        for i in cur:
            print('hello')
            for j in range(0,int(count/2)):
                print('hello')
                username,password=i
                user1.append(i[1])
                user2.append(i[1])
                user2.append(i[0])
                print(user1)
        if pas in user1:
            print('correct')
            for j in range(0,len(user2)):
                if user2[j]==pas:
                    print('WELCOME',user2[j+1],'!!!')
            admin_menu()
        elif pas not in user1:
            print('incorrect password')
        """

def STAFF():
    c='y'
    while c=='y':
        print("1. Add Patient")
        print("2. Remove patient")
        print("3. View patient list")
        print("4. Add to Staff-Patntient")
        print("5. Update record")
        print("6. Exit")
        choice=int(input("Enter choice: "))
        if choice == 1:
            pat_name=input('Please enter patient name: ')
            pat_gen=input('Please enter patient gender: ')
            pat_firstsymp=input('Please enter the date of first symptom(YYYY/MM/DD): ')
            pat_cont=input("Please enter patient's emergency contact number: ")
            insert_symp=("insert into patient values('"+pat_name+"','"+pat_gen+"','"+pat_firstsymp+"','"+pat_cont+"');")
            covid.commit()
            print('PATIENT ADDED')

        elif choice == 2:
            del_pat=input("Enter the name of the patient to be deleted: ")
            delete=("delete from patient where Patient_name='"+del_pat+"';")
            cur.execute(delete)
            print('PATIENT DELETED')
        elif choice == 3:
            patcount=cur.execute("select * from patient;")
            for i in cur:
                Patient_name,gender,date_of_first_symp,emergency_contact=i
                print(i)
        if choice==4:
            staff=input("Enter staff name: ")
            pat=input("Enter patient name: ")
            insert=("insert into pat_staff values('"+pat+"','"+staff+"')")
            cur.execute(insert)
            covid.commit()
        elif choice==5:
            pat=input("Enter the name of patient whose info you want to change: ")
            staff=input("Enter the name of new staff: ")
            updt=("Update pat_staff set staff_name='"+staff+"' where patient_name='"+pat+"';")
            cur.execute(updt)
            covid.commit()
            print('PATIENT UPDATED')
            
        else:
            print()

        c=input('Do you still want to continue in staff section? (y/n)')
    
    

t='y'
while t=='y' or t=='Y':
    print('\t\t1. ADMIN')
    print('\t\t2. STAFF')
    print('\t\t3. SYMPTOMS TEST')
    print('\t\t4. EXIT')    
    choice=int(input("Enter choice: "))
    if choice==1:
        admin()

    if choice==2:
        STAFF()
    
    if choice==3:
        symp_test()

    elif choice==4:
        break
    
    else:
        print()
        
    t=input('Do you still want to continue in covid management?(y/n) :')


cur.close()
covid.commit()
