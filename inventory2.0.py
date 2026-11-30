import mysql.connector
from tkcalendar import Calendar
from tkinter import Tk, Frame, LabelFrame, Button, Label, Entry, StringVar, END, RIDGE, TOP, X, LEFT, CENTER
from tkinter import ttk, messagebox, Toplevel
from PIL import Image, ImageTk
from foruser import Nscisuser
from Invent import Nscis
import tkinter as tk
from time import strftime


class Checkbutton:
    def __init__(self):
        pass

    def method(self):
        raise NotImplementedError

    def another_method(self):
        raise NotImplementedError

    def yet_another_method(self):
        raise NotImplementedError

    def place(self):
        raise NotImplementedError

class loginsys:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1050x760+200+50")
        self.root.title("Inventory Management System")
        self.root.resizable(False,False)    
    #======================================================================================================================================================================================================================================================================================================================================================================================================================================================    
       
        self.Admin_in=LabelFrame(bg="#191825",bd=5,relief=RIDGE)
        self.Admin_in.place(x=0,y=0,width=1050,height=760,)  
        
        self.Frame1_Cont=LabelFrame(self.Admin_in,border=5,bg="steel blue",relief=RIDGE)
        self.Frame1_Cont.place(x=0,y=145,width=1040,height=605)
   
        self.LeftMenu2=LabelFrame(self.Frame1_Cont,bd=5,relief=RIDGE,bg="#3876BF")
        self.LeftMenu2.place(x=0,y=0,width=230,height=480)
        self.lbl=LabelFrame( self.LeftMenu2,text="Login As a:",font=("goudy old style",15),relief=RIDGE,bg="silver",fg="#03001C",bd=3)
        self.lbl.place(x=0,y=160,height=160,relwidth=1)
        
        self.Lefet=Image.open("images/test.png")
        self.Lefet=self.Lefet.resize((140,140))
        self.Lefet=ImageTk.PhotoImage(self.Lefet)
        Left=Frame(self.LeftMenu2,bd=1,relief=RIDGE,bg="#3876BF")
        Left.place(x=0,y=0,width=220,height=155)
        lefty=Label(Left,image=self.Lefet)
        lefty.place(x=0,y=0,width=220,height=160)
        
        self.Nsc12=LabelFrame(self.Admin_in,bg="#80B3FF",bd=5,relief=RIDGE)
        self.Nsc12.place(x=0,y=0,relwidth=1,height=145)
        Nsc_icon=LabelFrame(self.Nsc12,bg="steel blue",width=150,height=130,bd=5,relief=RIDGE)
        Nsc_icon.place(x=0,y=0)
        
        self.Menulogo2=Image.open("images/nsc.png")
        self.Menulogo2=self.Menulogo2.resize((140,120))
        self.Menulogo2=ImageTk.PhotoImage(self.Menulogo2)
        lbl_menuLogo2=Label(Nsc_icon,image=self.Menulogo2)
        lbl_menuLogo2.pack(side=TOP,fill=X)
        
        self.Frame1_lgn=LabelFrame(self.Frame1_Cont,relief=RIDGE,border=5,bg="#0f4d7d")
        self.Frame1_lgn.place(x=230,y=0,width=800,height=480)
            
        self.Lgn=LabelFrame(self.Frame1_lgn,bd=1,relief=RIDGE,border=5,bg="steel blue")
        self.Lgn.place(x=0,y=50,relwidth=1,height=420)
        
        Frame1_lgn21=LabelFrame(self.Frame1_lgn,border=3,bg="#2D9596")
        Frame1_lgn21.place(x=0,y=0,relwidth=1,height=470)
        self.lbl3=Image.open("images/glo3.png")
        self.lbl3=self.lbl3.resize((460,400))
        self.lbl3=ImageTk.PhotoImage(self.lbl3)
        
        Lgn=LabelFrame(Frame1_lgn21,bd=4,relief=RIDGE,border=5,bg="steel blue")
        Lgn.place(x=0,y=60,width=470,height=405)
        lbl_nsc2=Label(Lgn,image=self.lbl3)
        lbl_nsc2.place(x=0,y=0,height=395,width=460)
        lbl2=LabelFrame(self.LeftMenu2,text="don't you have an account ?:",relief=RIDGE,font=("goudy old style",12),bg="silver",fg="#03001C",bd=3)
        lbl2.place(x=0,y=330,height=120,relwidth=1)
        
       
        self.label12=Label(self.Frame1_lgn,font=("goudy old style",20),bg="silver", bd=5,)
        self.label12.place(x=5,y=5,width=780)
        self.my_time_page12()
        
        lbl3=LabelFrame(self.LeftMenu2,text="Login As a:",font=("goudy old style",15),relief=RIDGE,bg="silver",fg="#03001C",bd=3)
        lbl3.place(x=0,y=160,height=160,relwidth=1)
        
        btn_Admin=Button( lbl3,text="Admin",command=lambda:self.Admin_all(),compound= LEFT,padx=1, anchor="w", 
                        font=("times new roman",14,"bold"),bg="#2D9596",bd=4,cursor="hand2")
        btn_Admin.place(x=35,y=20,height=50,width=150)

        btn_User=Button(lbl3,text="User",command=lambda:self.user_on(),compound= LEFT,padx=1, anchor="w", 
                        font=("times new roman",16,"bold"),bg="#9AD0C2",bd=5,cursor="hand2")
        btn_User.place(x=35,y=75,height=50,width=150)

        btn_Signup=Button(lbl2,text="Signup",command=lambda:self.signup(),compound= LEFT,padx=1, anchor="w", 
                        font=("times new roman",16,"bold"),bg="#DDF2FD",bd=5,cursor="hand2")
        btn_Signup.place(x=35,y=20,height=50,width=150)
      
        title=Label(self.Nsc12,text="Northern Samar Colleges \n Catarman N. Samar \n nsceduc@gmail.com nscportal.com ",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title.place(x=155,y=0,width=875,height=135)  
       
        sNsc12=LabelFrame(self.Admin_in,bg="#80B3FF",bd=5,relief=RIDGE)
        sNsc12.place(x=5,y=630,width=1030,height=115)
        lbl_footer= Label (sNsc12,text="\t\t\t Inventory Management | Northern Samar Colleges\n \t\t\t Develope by Canton lang ang Alam",font =("times new roman", 15,"bold"), bg= "#4d636d", bd=5,fg="white",anchor="w",padx=1)
        lbl_footer.place(y=0,x=0,relwidth=1,height=105)
                 
    def Admin_all(self):
        Frame1_lgn20=LabelFrame(self.Frame1_lgn,border=3,bg="#2D9596")
        Frame1_lgn20.place(x=0,y=0,relwidth=1,height=470)
        self.lbl3=Image.open("images/glo3.png")
        self.lbl3=self.lbl3.resize((460,400))
        self.lbl3=ImageTk.PhotoImage(self.lbl3)
        Lgn=LabelFrame(Frame1_lgn20,bd=4,relief=RIDGE,border=5,bg="steel blue")
        Lgn.place(x=0,y=60,width=470,height=405)
        lbl_nsc2=Label(Lgn,image=self.lbl3)
        lbl_nsc2.place(x=0,y=0,height=395,width=460)
         
        Lgn35=LabelFrame(Frame1_lgn20,bd=2,relief=RIDGE,bg="steel blue")
        Lgn35.place(x=470,y=60,width=315,height=405)
        
        self.label12=Label(self.Frame1_lgn,font=("goudy old style",20),bg="silver", bd=5,)
        self.label12.place(x=5,y=5,width=780)
        self.my_time_page12()
        
        self.Lgn32=Image.open("images/system.png")
        self.Lgn32=self.Lgn32.resize((120,120))
        self.Lgn32=ImageTk.PhotoImage(self.Lgn32)
        
        Lgn32=LabelFrame(self.Frame1_lgn,bd=2,relief='ridge',bg="steel blue")
        Lgn32.place(x=472,y=62,width=315,height=405)
       
        lbl=Label(Lgn32,text="Admin",font=("goudy old style",30),bg="#98E4FF",fg="#03001C")
        lbl.place(x=0,y=0,relwidth=1,height=50)
              
        icon_admin=LabelFrame(Lgn32,width=150,height=130,bd=1,bg='steel blue')
        icon_admin.place(x=90,y=60)
        self.userlogo=Image.open("images/admin.png")
        self.userlogo=self.userlogo.resize((120,120))
        self.userlogo=ImageTk.PhotoImage(self.userlogo)
        lbl_userlogo=Label(icon_admin,image=self.userlogo,relief='raised',bg='steel blue')
        lbl_userlogo.pack(side=TOP,fill=X)
     
        self.var_lgn_admin=StringVar()
        self.var_pass_admin=StringVar()
          
        lbl_login_admin=Label(Lgn32,text="Username:",font=("goudy old style",15),bg="steel blue")
        lbl_login_admin.place(x=10,y=210,height=40,width=130)  
        txt_login_admin=Entry(Lgn32,textvariable=self.var_lgn_admin,justify=tk.CENTER,font=("goudy old style",15),bd=1,bg="steel blue")
        txt_login_admin.place(x=130,y=210,height=40,width=150)

        lbl_Password_admin=Label(Lgn32,text="Password:",font=("goudy old style",15),bg="steel blue")
        lbl_Password_admin.place(x=10,y=260,width=130,height=40)
        txt_Password_admin=tk.Entry(Lgn32,textvariable=self.var_pass_admin,show="*",justify=tk.CENTER,font=("goudy old style",15),bg="steel blue",bd=1)
        txt_Password_admin.place(x=130,y=260,height=40,width=150)
       
        btn_login=Button(Lgn32,command=self.login,text="Login",font=("goudy old style",15,"bold"),bg="green",cursor="hand2",bd=5,relief=RIDGE,state='normal')
        btn_login.place(x=10,y=330,height=40,width=140)

        btn_Clr=Button(Lgn32,command=self.Clear_1,text="Clear",font=("goudy old style",15,"bold"),bg="red",cursor="hand2",bd=5,relief=RIDGE,state='normal')
        btn_Clr.place(x=155,y=330,height=40,width=140)
    #=================================================================================================================================================================================================================================================================================================        

    def login(self):
        if self.var_lgn_admin.get()==''or self.var_pass_admin.get()=='':
            messagebox.showerror("Error","'Login Faild!!",parent=self.root)
            
        elif self.var_lgn_admin.get()=="admin" and self.var_pass_admin.get()=="pass":
             self.msg='Welcome Admin!'
             messagebox.showinfo("login","Login\nSuccessfully",parent=self.root)        
             self.root.destroy()
             self.Adminonly()    
        else:
            self.msg='Invalid Username or Password!!'
            messagebox.showerror("Error","Incorrect password or usermane",parent=self.root)
    try:
         cnx=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
         cursor=cnx.cursor()
    
    except:
         
         messagebox.showerror("Error","data not found")
         
    def Clear_1(self):
           self.var_lgn_admin.set("")
           self.var_pass_admin.set("")
    def user_on(self):     
        self.var_lgnuser=StringVar()
        self.var_passuser=StringVar()
         
        Frame1_lgn21=LabelFrame(self.Frame1_lgn,border=3,bg="#2D9596")
        Frame1_lgn21.place(x=0,y=0,relwidth=1,height=470)
        
        self.label12=Label(self.Frame1_lgn,font=("goudy old style",20),bg="silver", bd=5,)
        self.label12.place(x=5,y=5,width=780)
        self.my_time_page12()
       
    #==================================================================================================================================================
        self.lbl3=Image.open("images/glo3.png")
        self.lbl3=self.lbl3.resize((460,400))
        self.lbl3=ImageTk.PhotoImage(self.lbl3)
        Lgn=LabelFrame(Frame1_lgn21,bd=4,relief=RIDGE,border=5,bg="steel blue")
        Lgn.place(x=0,y=60,width=470,height=405)
        lbl_nsc2=Label(Lgn,image=self.lbl3)
        lbl_nsc2.place(x=0,y=0,height=395,width=460)
         
        Lgn35=LabelFrame(Frame1_lgn21,bd=2,relief=RIDGE,bg="steel blue")
        Lgn35.place(x=470,y=60,width=315,height=405)
        
        lbl2=Label(Lgn35,text="User",font=("goudy old style",30),bg="#98E4FF",fg="#03001C")
        lbl2.place(x=0,y=0,relwidth=1,height=50)
        icon_user=LabelFrame(Lgn35,width=150,height=130,bd=1,bg='steel blue')
        icon_user.place(x=90,y=60)
        self.userlogo=Image.open("images/user4.png")
        self.userlogo=self.userlogo.resize((120,120))
        self.userlogo=ImageTk.PhotoImage(self.userlogo)
        lbl_userlogo=Label(icon_user,image=self.userlogo,relief='raised',bg='steel blue')
        lbl_userlogo.pack(side=TOP,fill=X)

        lbl_login=Label( Lgn35,text="Username: ",font=("goudy old style",15),bg="steel blue")
        lbl_login.place(x=10,y=215,height=40,width=130)
        self.Username=tk.Entry( Lgn35,textvariable=self.var_lgnuser,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue")
        self.Username.place(x=125,y=215,height=40,width=150)

        self.lbl_Password=Label( Lgn35,text="Password: ",font=("goudy old style",15),bg="steel blue")
        self.lbl_Password.place(x=10,y=265,width=130,height=40)
        self.Password=tk.Entry( Lgn35,textvariable=self.var_passuser,show="*",justify=CENTER,font=("goudy old style",15),bg="steel blue",bd=1)
        self.Password.place(x=125,y=265,height=40,width=150)
        
        eye=tk.Checkbutton(Lgn35,cursor="hand2",command=lambda:self.validate_password(),fg="lightyellow",bd=1,relief='groove',bg='steel blue') 
        eye.place(x=280,y=265,height=40,width=40)
       
        btn_signin=Button(Lgn35,command=lambda:self.sign_use(),text="Signin",font=("goudy old style",15,"bold"),bg="green",cursor="hand2",bd=5,relief=RIDGE,state='normal')
        btn_signin.place(x=10,y=330,height=40,width=140)

        btn_Clr=Button(Lgn35,command=lambda:self.Clearusse(),text="Clear",font=("goudy old style",15,"bold"),bg="red",cursor="hand2",bd=5,relief=RIDGE,state='normal')
        btn_Clr.place(x=155,y=330,height=40,width=140)
               
    def my_time_page12(self):
        time_string=strftime('Time:''%H:%M:%S %p \t  Date:%x  \t Day: %A')
        self.label12.config(text=time_string)
        self.label12.after(1000,self.my_time_page12)  
        
    def homepage2(self): 
        self.IMg=LabelFrame(self.root,relief=RIDGE,border=5,bg="silver")
        self.IMg.place(x=230,y=0,width=1305,height=840)
            
    #==================================================================================================================================================
    def sign_use(self):  
        password=self.Password.get()
        username= self.Username.get()
        try:
             mydb = mysql.connector.connect(host="localhost",user="root",password="Kipes182002",database="capstone")
             curs =mydb.cursor()    
             curs.execute("SELECT * FROM signup WHERE username=%s AND password=%s",(username,password)) 
             cur=curs.fetchone()   
             if cur:
                  messagebox.showinfo("Login", "Login successful!")
                  self.root.destroy()
                  self.useronly()
             else: 
                 messagebox.showerror("Login", "Invalid username or password")
                         
        except Exception as ex: 
          messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)
                  
    def Clearusse(self):
           self.var_lgnuser.set("")
           self.var_passuser.set("")
    #FRAME==================================================================================================================================================#==================================================================================================================================================   
    def signup(self):  
       
        self.var_Id=StringVar()
        self.var_FName=StringVar()
        self.var_MName=StringVar()
        self.var_LName=StringVar()
        self.var_User=StringVar()
        self.var_Pass=StringVar()
        self.var_Age=StringVar()
        self.var_Bdt=StringVar()
        self.var_Occ=StringVar()
        self.var_Gender=StringVar()
        
        Frame1_sign=LabelFrame(self.Frame1_lgn,border=5,bg="#4d636d")
        Frame1_sign.place(x=0,y=0,width=790,height=470)
        
        Frame7=LabelFrame(Frame1_sign,border=5,bg="steel blue")
        Frame7.place(x=230,y=50,width=550,height=410)
        
        Frame1_btn=LabelFrame(Frame7,border=5,bg="steel blue")
        Frame1_btn.place(x=100,y=320,width=370,height=60)
    #LOGO signup==================================================================================================================================================#==================================================================================================================================================
       
        lbl=Label(Frame1_sign,text="Signup",font=("goudy old style",30),bg="light yellow",fg="#03001C")
        lbl.place(x=0,y=0,relwidth=1,height=50)
        
        self.lbl4=Image.open("images/con1.png")
        self.lbl4=self.lbl4.resize((230,230))
        self.lbl4=ImageTk.PhotoImage(self.lbl4)
        Lgn=LabelFrame(Frame1_sign,bd=4,relief='raised',bg="steel blue")
        Lgn.place(x=0,y=55,width=230,height=250)
        lbl_nsc2=Label(Lgn,image=self.lbl4)
        lbl_nsc2.place(x=0,y=0,height=240,width=220)
        
        self.labelet=Label(Frame1_sign,font=("goudy old style",20),bg="silver", bd=5,)
        self.labelet.place(x=5,y=310,width=220,height=145)
        self.my_time_page3()
        
    # CONTENT==================================================================================================================================================#==================================================================================================================================================
        lbl_Id=Label(Frame7,text="ID:",font=("goudy old style",15),bg="steel blue").place(x=260,y=50,height=40,width=120)
        txt_Id=Entry(Frame7,textvariable=self.var_Id,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=370,y=50,height=40,width=140)

        lbl_name=Label(Frame7,text="F_Name:",font=("goudy old style",15),bg="steel blue").place(x=10,y=50,height=40,width=120)
        txt_name=Entry(Frame7,textvariable=self.var_FName,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=115,y=50,height=40,width=140)
        
        lbl_name=Label(Frame7,text="M_Name:",font=("goudy old style",15),bg="steel blue").place(x=10,y=100,height=40,width=120)
        txt_name=Entry(Frame7,textvariable=self.var_MName,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=115,y=100,height=40,width=140)
        
        lbl_name=Label(Frame7,text="L_Name:",font=("goudy old style",15),bg="steel blue").place(x=10,y=150,height=40,width=120)
        txt_name=Entry(Frame7,textvariable=self.var_LName,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=115,y=150,height=40,width=140)

        lbl_user=Label(Frame7,text="Username:",font=("goudy old style",15),bg="steel blue").place(x=10,y=200,height=40,width=120)
        txt_user=Entry(Frame7,textvariable=self.var_User,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=115,y=200,height=40,width=140)

        lbl_pass=Label(Frame7,text="Password:",font=("goudy old style",15),bg="steel blue").place(x=10,y=250,height=40,width=120)
        txt_pass=Entry(Frame7,textvariable=self.var_Pass,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=115,y=250,height=40,width=140)
        
        lbl_Age=Label(Frame7,text="Age:",font=("goudy old style",15),bg="steel blue").place(x=260,y=100,height=40,width=120)
        txt_Age=Entry(Frame7,textvariable=self.var_Age,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=370,y=100,height=40,width=140)
        
        lbl_Bdy=Label(Frame7,text="Birthdate:",font=("goudy old style",15),bg="steel blue").place(x=260,y=150,height=40,width=120)
        self.txt_Bdy=Entry(Frame7,textvariable=self.var_Bdt,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue")
        self.txt_Bdy.place(x=370,y=150,height=40,width=140)
        self.txt_Bdy.insert(0,'choose Date')
        self.txt_Bdy.bind("<1>",self.calendar)
        
        lbl_occ=Label(Frame7,text="Occupation:",font=("goudy old style",15),bg="steel blue").place(x=260,y=200,height=40,width=120)
        txt_occ=Entry(Frame7,textvariable=self.var_Occ,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=370,y=200,height=40,width=140)
        
        lbl_Gender=Label(Frame7,text="Gender",font=("goudy old style",15),bg="steel blue").place(x=260,y=250,height=40,width=120)
        txt_Gender=Entry(Frame7,textvariable=self.var_Gender,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue").place(x=370,y=250,height=40,width=140)

#Button==================================================================================================================================================#==================================================================================================================================================
        btn_Clear=Button(Frame1_btn,text="Clear",command=self.clear3,font=("goudy old style",15),bd=5,bg="light green",fg="black",cursor="hand2")
        btn_Clear.place(x=0,y=0,height=50,width=120)

        btn_save=Button(Frame1_btn,text="save",command=self.add_user,font=("goudy old style",15),bd=5,bg="green",fg="black",cursor="hand2")
        btn_save.place(x=120,y=0,height=50,width=120)

        btn_exit=Button(Frame1_btn,text="exit",command=self.exiter,font=("goudy old style",15),bd=5,bg="red",fg="black",cursor="hand2")
        btn_exit.place(x=240,y=0,height=50,width=120)  
        
    def my_time_page3(self):
        time_string=strftime('Time:''%H:%M:%S %p \n  Date:%x  \n Day: %A')
        self.labelet.config(text=time_string)
        self.labelet.after(1000,self.my_time_page3)  
        
    def homepage3(self): 
        self.IMger=LabelFrame(self.root,relief=RIDGE,border=5,bg="silver")
        self.IMger.place(x=230,y=0,width=1305,height=840)
    def calendar(self,event):
        global cal, date_window
        root=Toplevel()
        root.grab_set()    
        root.title('Choose Date')  
        root.geometry('250x220+590+370') 
        root.resizable(False,False)
        
        cal=Calendar(root,selectmode='day',date_pattern='mm/dd/yy')
        cal.place(x=0,y=0) 
        
        self.submit=Button(root,text='Submit',bg="silver",bd=5,cursor="hand2",activebackground='green',command=lambda:self.grab_datet())
        self.submit.place(x=80,y=190)
    def grab_datet(self): 
        self.txt_Bdy.delete(0,END)
        self.txt_Bdy.insert(0,cal.get_date())
                 
    def clear3(self):
        self.var_Id.set("")
        self.var_FName.set("")
        self.var_MName.set("")
        self.var_LName.set("")
        self.var_User.set("")
        self.var_Pass.set("")
        self.var_Age.set("")
        self.var_Bdt.set("")
        self.var_Occ.set("")
        self.var_Gender.set("")
        
    def add_user(self):
        cnx = mysql.connector.connect(user='root', password='Kipes182002', host='localhost', database='capstone')
        cursor=cnx.cursor()
        try:
            if self.var_Id.get()=="":
                messagebox.showerror('error','Id most required',parent=self.root)
            else:
                cursor=cnx.cursor()
                cursor.execute("INSERT INTO `signup`(`Id`, `Fname`,`M_name`,`lname`, `username`, `password`, `age`, `birthdate`, `occupation`, `Gender`) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                    self.var_Id.get(),
                    self.var_FName.get(), 
                    self.var_MName.get(), 
                    self.var_LName.get(), 
                    self.var_User.get(),
                    self.var_Pass.get(),
                    self.var_Age.get(),
                    self.var_Bdt.get(),
                    self.var_Occ.get(),
                    self.var_Gender.get()
                ))
                cnx.commit()
                messagebox.showinfo('success','Data inserted',parent=self.root)  
                self.clear3()       
        except Exception as ex:
                messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 
                
    def exiter(self):
        if messagebox.askyesno("Confirm","Do you Realy Want to Exit?",parent=self.root):
                self.root.destroy()
    def validate_password(self):
        if self.Password.cget('show')=='*':
            self.Password.config(show='')
        else:
            self.Password.config(show="*")             
    def useronly(self):
            root=Tk()
            self.old_obj=Nscisuser(root)   
            root.mainloop()           
    def Adminonly(self):
            root=Tk()
            self.old_obj=Nscis(root)
            root.mainloop()      
if __name__=="__main__":
    root =Tk()
    obj=loginsys(root)
    root.mainloop()
