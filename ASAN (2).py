#import modules
 
from tkinter import *
from tkinter import Label, Tk
from tkinter.tix import *
import mysql.connector as c
import tkinter.messagebox as MessageBox


#main functions


def Customer():
 window=Tk()
 window.geometry("900x800")
 window.configure(background="LightSteelBlue2")


 label_main=Label(window,text="CUSTOMER",fg="grey44",bg='LightSteelBlue2',font=("times",35,"bold"))
 label_main.pack()

#REGISTER
 def register():

    try:
        eid=int(t_eid.get())
    except ValueError:
        MessageBox.showinfo("Automobile Showroom Management System","Error!!")

    eid  = t_eid.get()
    name = t_name.get()
    phno = t_phno.get()
    email = t_email.get()
    address = t_address.get()
    car = t_car.get()


    if(eid ==""or name=="" or phno =="" or email=="" or address=="" or car==""):
            
            MessageBox.showinfo("Automobile Showroom Management System","All fields are required")
    else:


    
          con=c.connect(host="localhost",user="root",passwd="root",database="azhar")
          mycursor=con.cursor()
          mycursor.execute("insert into customer values('"+eid+"' , '"+ name+"' , '"+ phno +"' , '"+ email+"' , '"+ address +"','"+car+"')")
          con.commit()

          t_eid.delete(0, len(eid))
          t_name.delete(0, len(name))
          t_phno.delete(0, len(phno))
          t_email.delete(0, len(email))
          t_address.delete(0, len(address))
          t_car.delete(0, len(car))
          MessageBox.showinfo("Automobile Showroom Management System","REGISTERED SUCCESSFULLY!!")


#delete
 def delete():

    try:
        eid=int(t_eid.get())
    except ValueError:
        MessageBox.showinfo("Automobile Showroom Management System","Error!!")

    eid  = t_eid.get()
    name = t_name.get()
    phno = t_phno.get()
    email = t_email.get()
    address = t_address.get()
    car = t_car.get()
    if(eid == ""):
        MessageBox.showinfo("Delete Status", "ID is required")
    else: 
        con = c.connect(host="localhost", user="root", passwd="root", database="azhar")
        mycursor = con.cursor()
        mycursor.execute("Delete from customer where  CID='"+eid +"'")
        mycursor.execute("commit");

        t_eid.delete(0, len(eid))
        t_name.delete(0, len(name))
        t_phno.delete(0, len(phno))
        t_email.delete(0, len(email))
        t_address.delete(0, len(address))
        t_car.delete(0, len(car))
        MessageBox.showinfo("Delete Status", "Deleted Successfully");
        con.close()





#update

 def update():
    eid  = t_eid.get()
    name = t_name.get()
    phno = t_phno.get()
    email = t_email.get()
    address = t_address.get()
    car = t_car.get()

    if(eid =="" or name=="" or phno=="" or email=="" or address=="" or car==""):
        MessageBox.showinfo("Update Information", "All fields are required")
    else:
        con = c.connect(host="localhost", user="root", passwd="root", database="azhar")
        mycursor = con.cursor()
        mycursor.execute("Update customer set Cname= '"+ name+"' , CPhno='"+ phno +"' , CEmail='"+ email+"' , CAdd'"+ address +"',Car='"+car+"' where CID='"+eid +"' ")
        con.commit()

 #search
 def search():
      root= Tk()
      root.title("Info")
      root.geometry("200x200")

      eid=t_eid.get()

      try:
            eid=int(t_eid.get())
      except ValueError:
            MessageBox.showinfo("Automobile Showroom Management System","ERROR!")
      
      if(eid==""):
            MessageBox.showinfo("Automobile Showroom Management System","Employee ID must be entered to obtained the registered details")
      else:
            listbox = Listbox(root)
            con=c.connect(host="localhost",user="root",passwd="root",database="azhar")
            mycursor=con.cursor()
            mycursor.execute("select * from customer where CID='"+ t_eid.get() +"'")
            rows=mycursor.fetchall()
            
            for x in rows:
                  listbox.insert(0,"Employee ID:" ,x[0])
                  listbox.insert(0,"NAME: ", x[1])
                  listbox.insert(0,"PHONE NO:",x[2])
                  listbox.insert(0,"EMAIL ID:", x[3])
                  listbox.insert(0,"ADDRESS:", x[4])
                  listbox.insert(0,"CAR MODEL:", x[5])
                  listbox.pack()
            t_eid.delete(0, 'end')  
            
            con.close()
      root.mainloop()

        
        


        
 
        
   

    
#customlabel
 label1=Label(window,text="Enter the customer id:",fg="grey44",bg="LightSteelBlue2",font=("times",20,"bold"))
 label1.place(x=60,y=300)

 label1=Label(window,text="Enter your name:",fg="grey44",bg="LightSteelBlue2",font=("times",20,"bold"))
 label1.place(x=60,y=350)


 label2=Label(window,text="Phone no:",fg="grey44",bg="LightSteelBlue2",font=("times",20,"bold"))
 label2.place(x=60,y=400)

 label3=Label(window,text="Email:",fg="grey44",bg="LightSteelBlue2",font=("times",20,"bold"))
 label3.place(x=60,y=450)
 
 label4=Label(window,text="Address:",fg="grey44",bg="LightSteelBlue2",font=("times",20,"bold"))
 label4.place(x=60,y=500)

 label5=Label(window,text="Car model",fg="grey44",bg="LightSteelBlue2",font=("times",20,"bold"))
 label5.place(x=60,y=550)


#textbox
 t_eid=Entry(window,font=("times",16))
 t_eid.place(x=400,y=300,width=350,height=30)

 t_name=Entry(window,font=("times",16))
 t_name.place(x=400,y=350,width=350,height=30)

 t_phno=Entry(window,font=("times",16))
 t_phno.place(x=400,y=400,width=350,height=30)

 t_email=Entry(window,font=("times",16))
 t_email.place(x=400,y=450,width=350,height=30)

 t_address=Entry(window,font=("times",16))
 t_address.place(x=400,y=500,width=350,height=30)

 t_car=Entry(window,font=("times",16))
 t_car.place(x=400,y=550,width=350,height=30)




#Buttons
 register=Button(window,text="REGISTER",fg="white",font=("times",20,"bold"),bg="grey44",command=register)
 register.place(x=100,y=650)

 delete=Button(window,text="DELETE",fg="white",font=("times",20,"bold"),bg="grey44",command=delete)
 delete.place(x=300,y=650)

 update=Button(window,text="UPDATE",fg="white",font=("times",20,"bold"),bg="grey44",command=update)
 update.place(x=500,y=650)

 search=Button(window,text="SEARCH",fg="white",font=("times",20,"bold"),bg="grey44",command=search)
 search.place(x=700,y=650)

 back=Button(window,text="BACK",fg="white",font=("times",20,"bold"),bg="grey44",command=quit)
 back.place(x=900,y=650)

#functions
def staff():
    window=Tk()
    window.title("Staff management window")
    window.geometry("900x800")
    window.configure(background="LightSteelBlue2")
    label4= Label (window,text="STAFF MANAGEMENT",bg="LightSteelBlue2",fg="grey44",font=("Times", 35, "bold"))
    label4.place(x=300,y=0)
    label4.pack()


    def register():
        try:
            age = int(t_age.get())
            Empid=int(t_Empid.get())
        except ValueError:
            MessageBox.showinfo("Automobile Showroom Management System","Error!!")

        Empid=t_Empid.get()
        name=t_name.get()
        age=t_age.get()
        Hidt=t_Hidt.get()
        Desig=t_Desig.get()



        if(Empid=="" or name=="" or age=="" or Hidt=="" or Desig=="" ):
            
            MessageBox.showinfo("Automobile Showroom Management System","All fields are required")
        elif (age<='17'):
            
            MessageBox.showinfo("Automobile Showroom Management System","Your age must be 18 or above")
        else:
            con = c.connect(host="localhost",user="root", password="root", database="azhar")
            cursor = con.cursor()
            cursor.execute("insert into admin values('"+Empid+"' , '"+name+"' , '"+age+"' , '"+ Hidt+"' , '"+Desig +"')")
            con.commit()
            
            
            t_name.delete(0, len(name))
            t_age.delete(0, len(age))
            t_Hidt.delete(0, len(Hidt))
            t_Empid.delete(0, len(Empid))
            t_Desig.delete(0, len(Desig))
            MessageBox.showinfo("Automobile Showroom Management System", "Registration Succesful")
            con.close()





 



    def update():
        try:
            age = int(t_age.get())
            Empid=int(t_Empid.get())
        except ValueError:
            MessageBox.showinfo("Automobile Showroom Management System","ERROR!!")

        Empid = t_Empid.get()
        name = t_name.get()
        age = t_age.get()
        Hidt = t_Hidt.get()
        Desig = t_Desig.get()
      
        if(Empid==""):
            MessageBox.showinfo("Automobile Showroom Management System","Employee ID must be entered to update any infomation")

        elif(age<='17'):
            MessageBox.showinfo("Automobile Showroom Management System","Age cannot be updated to less than 18")
      
            
        else:
            con=c.connect(host="localhost", user="root",password="root",database="azhar")
            cursor=con.cursor()
            cursor.execute("update admin set name='"+ ename +"' where Empid='"+ eid +"'")
            cursor.execute("update admin set age='"+ age +"' where Empid='"+ eid +"'")
            cursor.execute("update admin set HiD='"+ hdate +"' where Empid='"+ eid +"'")
            cursor.execute("update admin set Desig='" + desgn + "' where Empid='" + eid + "'")
            con.commit()

            t_name.delete(0, len(name))
            t_age.delete(0, len(age))
            t_Hidt.delete(0, len(Hidt))
            t_Empid.delete(0, len(Empid))
            t_Desig.delete(0, len(Desig))
            MessageBox.showinfo("Automobile Showroom Management System","Information updated successfully")
            con.close()



    def search():

        root = Tk()
        root.title("Info")
        root.geometry("200x200")

        Empid = t_Empid.get()

        try:
            Empid = int(t_Empid.get())
        except ValueError:
            MessageBox.showinfo("Automobile Showroom Management System", "ERROR!")

        if (Empid == ""):
            MessageBox.showinfo("Automobile Showroom Management System","Employee ID must be entered to obtained the registered details")
        else:
            listbox = Listbox(root)
            con = c.connect(host="localhost", user="root", passwd="root", database="azhar")
            mycursor = con.cursor()
            mycursor.execute("select * from admin where EmpID='" + t_Empid.get() + "'")
            rows = mycursor.fetchall()

            for x in rows:
                listbox.insert(0, "Employee ID:", x[0])
                listbox.insert(0, "NAME: ", x[1])
                listbox.insert(0, "AGE:", x[2])
                listbox.insert(0, "HIRE DATE:", x[3])
                listbox.insert(0, "DESIGNATION:", x[4])

                listbox.pack()
                t_Empid.delete(0, 'end')

                con.close()
            root.mainloop()

    #labels
    Empid=Label(window,text="EmpID:",font=("times",25,"bold"),bg="LightSteelBlue2", fg="grey44")
    Empid.place(x=60,y=350)

    name=Label(window,text="Name:",font=("times",25,"bold"), bg="LightSteelBlue2",fg="grey44")
    name.place(x=60,y=400)

    age=Label(window,text="Age:",font=("times",25,"bold"),bg="LightSteelBlue2",fg="grey44")
    age.place(x=60,y=450)

    Hidt=Label(window,text="Hire Date:",font=("times",25,"bold"),bg="LightSteelBlue2",fg="grey44")
    Hidt.place(x=60,y=500)

    Desig=Label(window,text="Designation:",font=("times",25,"bold"),bg="LightSteelBlue2",fg="grey44")
    Desig.place(x=60,y=550)



    #textboxes
    t_Empid= Entry(window,font=("times",16))
    t_Empid.place(x=250,y=360,width=350,height=30)

    t_name= Entry(window,font=("times",16))
    t_name.place(x=250,y=410,width=350,height=30)

    t_age= Entry(window,font=("times",16))
    t_age.place(x=250,y=460,width=350,height=30)

    t_Hidt= Entry(window,font=("times",16))
    t_Hidt.place(x=250,y=510,width=350,height=30)

    t_Desig= Entry(window,font=("times",16))
    t_Desig.place(x=250,y=560,width=350,height=30)





    #buttons
    register=Button(window,text="Register",font=("times",20,"bold"),bg="grey44",fg='white',width=9, command=register)
    register.place(x=60,y=650)

    updat=Button(window,text="Update",font=("times",20,"bold"),bg="grey44",fg='white',width=9, command=update)
    updat.place(x=240,y=650)

    search=Button(window,text="Search",font=("times",20,"bold"),bg="grey44",fg='white',width=9, command=search)
    search.place(x=420,y=650)


#CARS
def cars():
 window=Tk()
 window.geometry("900x800")
 window.configure(background="LightSteelBlue2")


 label_main=Label(window,text="CARS",bg="LightSteelBlue2",fg="grey44",font=("times",35,"bold"))
 label_main.pack()

#REGISTER
 def register():

    try:
        eid=int(t_eid.get())
    except ValueError:
        MessageBox.showinfo("Automobile Showroom Management System","Error!!")

    crid  = t_Crno.get()
    cmpy = t_company.get()
    phno = t_model.get()
    type = t_type.get()
    nosold = t_nosold.get()
    price = t_price.get()


    if(eid ==""or name=="" or phno =="" or email=="" or address=="" or car==""):
            
            MessageBox.showinfo("Automobile Showroom Management System","All fields are required")
    else:


    
          con=c.connect(host="localhost",user="root",passwd="root",database="azhar")
          mycursor=con.cursor()
          mycursor.execute("insert into customer values('"+Crno+"' , '"+ company+"' , '"+ model +"' , '"+ type+"' , '"+ nosold +"','"+price+"')")
          con.commit()

          t_eid.delete(0, len(eid))
          t_name.delete(0, len(name))
          t_phno.delete(0, len(phno))
          t_email.delete(0, len(email))
          t_address.delete(0, len(address))
          t_car.delete(0, len(car))
          MessageBox.showinfo("Automobile Showroom Management System","REGISTERED SUCCESSFULLY!!")


#delete
 def delete():

    try:
        eid=int(t_eid.get())
    except ValueError:
        MessageBox.showinfo("Automobile Showroom Management System","Error!!")

    crid  = t_Crno.get()
    cmpy = t_company.get()
    phno = t_model.get()
    type = t_type.get()
    nosold = t_nosold.get()
    price = t_price.get()
    
    if(eid == ""):
        MessageBox.showinfo("Delete Status", "ID is required")
    else: 
        con = c.connect(host="localhost", user="root", passwd="root", database="azhar")
        mycursor = con.cursor()
        mycursor.execute("Delete from customer where  CID='"+Crid +"'")
        mycursor.execute("commit");

        t_Crno.delete(0, len(eid))
        t_company.delete(0, len(name))
        t_model.delete(0, len(phno))
        t_type.delete(0, len(email))
        t_nosold.delete(0, len(address))
        t_price.delete(0, len(car))
        MessageBox.showinfo("Delete Status", "Deleted Successfully");
        con.close()





#update

 def update():
    crid  = t_Crno.get()
    cmpy = t_company.get()
    phno = t_model.get()
    type = t_type.get()
    nosold = t_nosold.get()
    price = t_price.get()

    if(eid =="" or name=="" or phno=="" or email=="" or address=="" or car==""):
        MessageBox.showinfo("Update Information", "All fields are required")
    else:
        con = c.connect(host="localhost", user="root", passwd="root", database="azhar")
        mycursor = con.cursor()
        mycursor.execute("Update customer set nosold='"+CrNo+"'")
        con.commit()

 #search
 def search():
      root= Tk()
      root.title("Info")
      root.geometry("200x200")

      eid=t_eid.get()

      try:
            eid=int(t_eid.get())
      except ValueError:
            MessageBox.showinfo("Automobile Showroom Management System","ERROR!")
      
      if(eid==""):
            MessageBox.showinfo("Automobile Showroom Management System","Employee ID must be entered to obtained the registered details")
      else:
            listbox = Listbox(root)
            con=c.connect(host="localhost",user="root",passwd="root",database="azhar")
            mycursor=con.cursor()
            mycursor.execute("select * from customer where CID='"+ t_CrNo.get() +"'")
            rows=mycursor.fetchall()
            
            for x in rows:
                  listbox.insert(0,"CAR ID:" ,x[0])
                  listbox.insert(0,"COMPANY: ", x[1])
                  listbox.insert(0,"MODEL:",x[2])
                  listbox.insert(0,"TYPE:", x[3])
                  listbox.insert(0,"NO. OF UNITS SOLD:", x[4])
                  listbox.insert(0,"PRICE:", x[5])
                  listbox.pack()
            t_CrNod.delete(0, 'end')  
            
            con.close()
      root.mainloop()
      
 def show():
    root= Tk()
    root.title("Info")
    root.geometry("200x200")

      
    con = c.connect(host = "localhost", user = "root", passwd = "root", database = "azhar")
    mycursor = con.cursor()
    listbox=Listbox(root)
    listbox.place(x=290,y=30)
    mycursor.execute("select * from cars")
    rows = mycursor.fetchall
    listbox.delete(0, list.size())

    for row in rows:
        insertdata = str(row[0])+ '      '+ row[1]
        listbox.insert(list.size()+1, insertdata)

    con.close
                         

        
        


        
 
        
   

    
#CARS LABEL
 label1=Label(window,text="Enter the car id:",fg="grey44",bg='LightSteelBlue2',font=("times",20,"bold"))
 label1.place(x=60,y=300)

 label1=Label(window,text="Enter the company:",fg="grey44",bg='LightSteelBlue2',font=("times",20,"bold"))
 label1.place(x=60,y=350)


 label2=Label(window,text="Model:",fg="grey44",bg='LightSteelBlue2',font=("times",20,"bold"))
 label2.place(x=60,y=400)

 label3=Label(window,text="Type:",fg="grey44",bg='LightSteelBlue2',font=("times",20,"bold"))
 label3.place(x=60,y=450)
 
 label4=Label(window,text="No of units sold:",fg="grey44",bg='LightSteelBlue2',font=("times",20,"bold"))
 label4.place(x=60,y=500)

 label5=Label(window,text="Price:",fg="grey44",bg='LightSteelBlue2',font=("times",20,"bold"))
 label5.place(x=60,y=550)


#textbox
 t_crid=Entry(window,font=("times",16))
 t_crid.place(x=400,y=300,width=350,height=30)

 t_cmpy=Entry(window,font=("times",16))
 t_cmpy.place(x=400,y=350,width=350,height=30)

 t_model=Entry(window,font=("times",16))
 t_model.place(x=400,y=400,width=350,height=30)

 t_type=Entry(window,font=("times",16))
 t_type.place(x=400,y=450,width=350,height=30)

 t_nosold=Entry(window,font=("times",16))
 t_nosold.place(x=400,y=500,width=350,height=30)

 t_price=Entry(window,font=("times",16))
 t_price.place(x=400,y=550,width=350,height=30)




#Buttons
 register=Button(window,text="ADD CAR",fg="white",font=("times",20,"bold"),bg="grey44",command=register)
 register.place(x=100,y=650)

 delete=Button(window,text="DELETE",fg="white",font=("times",20,"bold"),bg="grey44",command=delete)
 delete.place(x=300,y=650)

 update=Button(window,text="UPDATE",fg="white",font=("times",20,"bold"),bg="grey44",command=update)
 update.place(x=500,y=650)

 search=Button(window,text="SEARCH",fg="white",font=("times",20,"bold"),bg="grey44",command=search)
 search.place(x=700,y=650)

 back=Button(window,text="BACK",fg="white",font=("times",20,"bold"),bg="grey44",command=quit)
 back.place(x=900,y=650)
 
 showall=Button(window,text="SHOW",fg="white",font=("times",20,"bold"),bg="grey44",command=show)
 showall.place(x=1100,y=650)


 
def main_window():
 root= Tk()
 root.title(" ASAN Automobile Showroom Management system")
 root.geometry("1920x1080")
 root.configure(background="LightSteelBlue2")

 label1=Label (root, text='ASAN Automobile showroom',bg="LightSteelBlue2",fg="white",font=("Courier",50, "bold"))
 label1.place(x=500,y=0)
 label2=Label(root, text='Dont dream it,drive it', bg="LightSteelBlue2", fg="white",font=("Courier", 20, "italic")) 
 label2.place(x=700,y=60)
 label3=Label (root,text="TRUSTED SINCE 2000", bg="LightSteelBlue2", fg="white",font=("Courier", 15, "italic"))
 label3.place(x=755,y=90)
 customer=Button(root,text="CUSTOMER",fg="white",bg="grey44",font=("times",30,"bold"),command=Customer)
 customer.place(x=500,y=650)
 admin=Button(root,text="ADMIN",fg="white",bg="grey44",font=("times",30,"bold"),command=staff)
 admin.place(x=850,y=650)
 car=Button(root,text="CARS",fg="white",bg="grey44",font=("times",30,"bold"),command=cars)
 car.place(x=1100,y=650)
 exitt=Button(root,text="EXIT",fg="white",bg="grey44",font=("times",30,"bold"),command=quit)
 exitt.place(x=1300,y=650)
 
# Designing window for registration

def register():
    global register_screen
    register_screen = Toplevel(main_screen)
    register_screen.title("Register")
    register_screen.geometry("300x250")
 
    global username
    global password
    global username_entry
    global password_entry
    username = StringVar()
    password = StringVar()
 
    Label(register_screen, text="Please enter details below").pack()
    Label(register_screen, text="").pack()
    username_lable = Label(register_screen, text="Username * ")
    username_lable.pack()
    username_entry = Entry(register_screen, textvariable=username)
    username_entry.pack()
    password_lable = Label(register_screen, text="Password * ")
    password_lable.pack()
    password_entry = Entry(register_screen, textvariable=password, show='*')
    password_entry.pack()
    Label(register_screen, text="").pack()
    Button(register_screen, text="Register", width=10, height=1, bg="blue", command = register_user).pack()
 
 
# Designing window for login 
 
def login():
    global login_screen
    login_screen = Toplevel(main_screen)
    login_screen.title("Login")
    login_screen.geometry("300x250")
    Label(login_screen, text="Please enter details below to login").pack()
    Label(login_screen, text="").pack()
 
    global username_verify
    global password_verify
 
    username_verify = StringVar()
    password_verify = StringVar()
 
    global username_login_entry
    global password_login_entry
 
    Label(login_screen, text="Username * ").pack()
    username_login_entry = Entry(login_screen, textvariable=username_verify)
    username_login_entry.pack()
    Label(login_screen, text="").pack()
    Label(login_screen, text="Password * ").pack()
    password_login_entry = Entry(login_screen, textvariable=password_verify, show= '*')
    password_login_entry.pack()
    Label(login_screen, text="").pack()
    Button(login_screen, text="Login", width=10, height=1, command = login_verify).pack()
    
# Implementing event on register button
 
def register_user():
 
    username_info = username.get()
    password_info = password.get()
 
    file = open(username_info, "w")
    file.write(username_info + "\n")
    file.write(password_info)
    file.close()
 
    username_entry.delete(0, END)
    password_entry.delete(0, END)
 
    Label(register_screen, text="Registration Success", fg="green", font=("calibri", 11)).pack()
 
# Implementing event on login button 
 
def login_verify():
    username1 = username_verify.get()
    password1 = password_verify.get()
    username_login_entry.delete(0, END)
    password_login_entry.delete(0, END)
 
    list_of_files = os.listdir()
    if username1 in list_of_files:
        file1 = open(username1, "r")
        verify = file1.read().splitlines()
        if password1 in verify:
            login_sucess()
 
        else:
            password_not_recognised()
 
    else:
        user_not_found()
    
 
#popup for login success
 
def login_sucess():
    global login_success_screen
    login_success_screen = Toplevel(login_screen)
    login_success_screen.title("Success")
    login_success_screen.geometry("150x100")
    Label(login_success_screen, text="Login Success").pack()
    Button(login_success_screen, text="OK", command=delete_login_success).pack()
    main_window()
    login_screen.destroy
 
#popup for login invalid password
 
def password_not_recognised():
    global password_not_recog_screen
    password_not_recog_screen = Toplevel(login_screen)
    password_not_recog_screen.title("Success")
    password_not_recog_screen.geometry("150x100")
    Label(password_not_recog_screen, text="Invalid Password ").pack()
    Button(password_not_recog_screen, text="OK", command=delete_password_not_recognised).pack()
 
#popup for user not found
 
def user_not_found():
    global user_not_found_screen
    user_not_found_screen = Toplevel(login_screen)
    user_not_found_screen.title("Success")
    user_not_found_screen.geometry("150x100")
    Label(user_not_found_screen, text="User Not Found").pack()
    Button(user_not_found_screen, text="OK", command=delete_user_not_found_screen).pack()
 
# Deleting popups
 
def delete_login_success():
    login_success_screen.destroy()

 
def delete_password_not_recognised():
    password_not_recog_screen.destroy()
 
 
def delete_user_not_found_screen():
    user_not_found_screen.destroy()
 
 
#Main(first) window
 
def main_account_screen():
    global main_screen
    main_screen = Tk()
    main_screen.geometry("300x250")
    main_screen.title("Account Login")
    Label(text="Select Your Choice", width="300", height="2", font=("Calibri", 13)).pack()
    Label(text="").pack()
    Button(text="Login", height="2", width="30", command = login).pack()
    Label(text="").pack()
    Button(text="Register", height="2", width="30", command=register).pack()
 
    main_screen.mainloop()
    
def initialize_database():
    # Connect to MySQL server (without specifying database)
    con = c.connect(host="localhost", user="root", passwd="root")
    mycursor = con.cursor()
    
    # Create database if it does not exist
    mycursor.execute("CREATE DATABASE IF NOT EXISTS azhar")
    mycursor.execute("USE azhar")
    
    # Create customer table if it does not exist
    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS customer (
            CID INT PRIMARY KEY,
            Cname VARCHAR(100),
            CPhno VARCHAR(15),
            CEmail VARCHAR(100),
            CAdd VARCHAR(255),
            Car VARCHAR(50)
        )
    """)
    
    # Create admin (staff) table if it does not exist
    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            EmpID INT PRIMARY KEY,
            Name VARCHAR(100),
            Age INT,
            HiD DATE,
            Desig VARCHAR(100)
        )
    """)
    
    # Create cars table if it does not exist
    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS cars (
            CarID INT PRIMARY KEY,
            Company VARCHAR(100),
            Model VARCHAR(100),
            Type VARCHAR(50),
            NoSold INT,
            Price DECIMAL(10,2)
        )
    """)
    
    # Insert dummy data if the tables are empty
    mycursor.execute("SELECT COUNT(*) FROM customer")
    if mycursor.fetchone()[0] == 0:
        mycursor.execute("""
            INSERT INTO customer (CID, Cname, CPhno, CEmail, CAdd, Car)
            VALUES (1, 'John Doe', '1234567890', 'john@example.com', '123 Elm Street', 'Toyota Corolla')
        """)
    
    mycursor.execute("SELECT COUNT(*) FROM admin")
    if mycursor.fetchone()[0] == 0:
        mycursor.execute("""
            INSERT INTO admin (EmpID, Name, Age, HiD, Desig)
            VALUES (101, 'Alice Smith', 30, '2022-01-15', 'Manager')
        """)
    
    mycursor.execute("SELECT COUNT(*) FROM cars")
    if mycursor.fetchone()[0] == 0:
        mycursor.execute("""
            INSERT INTO cars (CarID, Company, Model, Type, NoSold, Price)
            VALUES (1, 'Toyota', 'Camry', 'Sedan', 50, 30000.00)
        """)
    
    con.commit()
    con.close()

# Call the function to initialize the database
initialize_database()
 
main_account_screen()









