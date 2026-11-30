import qrcode
import calendar
from tkinter import*
import mysql.connector
from tkinter import Tk
from time import strftime
from PIL import Image,ImageTk
from datetime import datetime
from tkinter import messagebox
from tkinter import ttk,messagebox
from resizeimage import resizeimage


class Nscisuser:
    def __init__(self, root):
        self.root=root
        self.root.geometry("1925x1025+0+0")
        self.root.title("Inventory Management System")
        self.root.config(bg="lightblue")
        self.root.focus_force()
               
#==============================ADMIN================================================================================================================================ ================================================================       
        
    #======================================================================================================================================================================================================================================================================================================================================================================================================================================================
        
        Menu=LabelFrame(self.root,relief=RIDGE,border=5,bg="#191825")
        Menu.place(x=0,y=0,width=230,height=1055) 
        
        self.IMg=LabelFrame(self.root,relief=RIDGE,border=5,bg="silver")
        self.IMg.place(x=230,y=0,width=1690,height=1055)
     
        self.cont=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        self.cont.place(x=0,y=100,width=1120,height=845)
        
        cont3=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        cont3.place(x=0,y=0,relwidth=1,height=100)
        tandd=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        tandd.place(x=1120,y=100,width=560,height=845)
        
        self.Menulogo=Image.open("images/nsc.png")
        self.Menulogo=self.Menulogo.resize((150,150))
        self.Menulogo=ImageTk.PhotoImage(self.Menulogo)
        LeftMenu=LabelFrame(Menu,bd=1,relief=RIDGE,bg="#0f4d7d")
        LeftMenu.place(x=0,y=200,relwidth=1,height=845)
        
        lbl_menuLogo=Label(LeftMenu,image=self.Menulogo,bg="white")
        lbl_menuLogo.pack(side=TOP,fill=X)
        
        cont_nc=Frame(Menu,relief=RIDGE,border=5,bg="steel blue")
        cont_nc.place(x=0,y=0,relwidth=1,height=200)
        self.nsc2=Image.open("images/litsa.jpg")
        self.nsc2=self.nsc2.resize((220,200))
        self.nsc2=ImageTk.PhotoImage(self.nsc2)
        lbl_nsc2=Label(cont_nc,image=self.nsc2,bg="white",fg="black")
        lbl_nsc2.pack(fill=X)
        
        title1= Label(cont3,text="Northern Samar Colleges \n Catarman N. Samar \n nsceduc@gmail.com nscportal.com ", font=("goudy old style", 15), bg="#0f4d7d", fg="white")
        title1.place(x=0,y=0,relwidth=1,height=90)
        
        self.homepage=PhotoImage(file="images/homepage.png") 
        btn_homepage=Button(LeftMenu,text="Homepage",image=self.homepage,command=lambda:self.homepage2(),compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        btn_homepage.place(x=0,y=225,height=65,relwidth=1)
        
        
        self.icon_Invt=PhotoImage(file="images/Invt.png") 
        btn_INVENTORY=Button(LeftMenu,text="Inventory",image=self.icon_Invt,command=lambda:self.inventory(),compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2")
        btn_INVENTORY.place(x=0,y=260,height=55,relwidth=1)
       
        
        self.icon_lib=PhotoImage(file="images/lib.png")
        btn_Library=Button(LeftMenu,text="Library",image=self.icon_lib,command=lambda:self.library(),compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2")
        btn_Library.place(x=0,y=315,height=55,relwidth=1)
       
        self.icon_list=PhotoImage(file="images/list.png")
        btn_List=Button(LeftMenu,text="Item Reciept",command=lambda:self.Item(),image=self.icon_list,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2")
        btn_List.place(x=0,y=370,height=55,relwidth=1)
        
        self.icon_qr=PhotoImage(file="images/qr2.png")
        btn_Qr=Button(LeftMenu,text="Book Reciept",command=lambda:self.book (),image=self.icon_qr,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2")
        btn_Qr.place(x=0,y=425,height=55,relwidth=1)
       
        self.icon_about=PhotoImage(file="images/about.png")
        btn_exit=Button(LeftMenu,text="About",justify=CENTER,command=lambda:self.about(),image=self.icon_about,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2")
        btn_exit.place(x=0,y=480,height=55,relwidth=1)
        
        self.icon_exit=PhotoImage(file="images/exit.gif")
        btn_exit=Button(LeftMenu,text="Exit",justify=CENTER,command=lambda:self.exiter(),image=self.icon_exit,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2")
        btn_exit.place(x=0,y=535,height=55,relwidth=1)
        
        
    #============================================================================================================================================================================================================================
            
        self.nsc=Image.open("images/nscis.png")
        self.nsc=self.nsc.resize((900,630))
        self.nsc=ImageTk.PhotoImage(self.nsc)
        lbl_nsc=Label(self.cont,image=self.nsc,bg="black")
        lbl_nsc.place(x=0,y=0,relheight=1,relwidth=1)

        title4=Label(LeftMenu,text="MENU",font=("goudy old style",30),bg="#0f4d7d",fg="Black")
        title4.place(x=0,y=155,relwidth=1,height=50)
        lbl_footer1=LabelFrame(self.IMg,bg="#80B3FF",bd=5,relief=RIDGE)
        lbl_footer1.place(x=0,y=740,relwidth=1,height=90)
        lbl_footer= Label (lbl_footer1,justify=CENTER,text="\t\t\t\t\t Inventory Management | Northern Samar Colleges\n \t\t\t\t\t Develope by KJJ'S",font =("times new roman", 15,"bold"), bg= "#4d636d", bd=5,fg="white",anchor="w",padx=1)
        lbl_footer.place(y=0,x=0,relwidth=1,height=80)  
        
        self.label=Label(tandd,font=("goudy old style",20),bg= "white", bd=5,)
        self.label.place(x=0,y=28,relwidth=1,height=100)
        self.my_time_page()
        
    def my_time_page(self):
        time_string=strftime('Time:''%H:%M:%S %p \n  Date:%x  \n Day: %A')
        self.label.config(text=time_string)
        self.label.after(1000,self.my_time_page)     
     #====ITEM LIST========================================================================================================================================================================================================================================================================================
   
    def homepage2(self):  
        
        cont3=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        cont3.place(x=0,y=0,relwidth=1,height=100)
           
        title1= Label(cont3,text="Northern Samar Colleges \n Catarman N. Samar \n nsceduc@gmail.com nscportal.com ", font=("goudy old style", 15), bg="#0f4d7d", fg="white")
        title1.place(x=0,y=0,relwidth=1,height=90)   
        
        cont=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        cont.place(x=0,y=100,width=1050,height=640)
        
        tandd=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        tandd.place(x=1050,y=100,width=245,height=640)
         
        self.nsc=Image.open("images/nscis.png")
        self.nsc=self.nsc.resize((1040,630))
        self.nsc=ImageTk.PhotoImage(self.nsc)
        lbl_nsc=Label(cont,image=self.nsc,bg="black")
        lbl_nsc.place(x=0,y=0,height=630,width=1040)
        
        
        footer=LabelFrame(self.IMg,bg="#80B3FF",bd=5,relief=RIDGE)
        footer.place(x=0,y=740,relwidth=1,height=90)
        lbl_footer= Label (footer,justify=CENTER,text="\t\t\t\t\t Inventory Management | Northern Samar Colleges\n \t\t\t\t\t Develope by KJJ'S",font =("times new roman", 15,"bold"), bg= "#4d636d", bd=5,fg="white",anchor="w",padx=1)
        lbl_footer.place(y=0,x=0,relwidth=1,height=80) 
         
        self.label=Label(tandd,font=("goudy old style",20),bg= "white", bd=5,)
        self.label.place(x=5,y=28)
        self.my_time_page()
    
    def inventory(self):     
        self.Menu1=LabelFrame(self.IMg,relief=RIDGE,border=3,bg="#191825",fg="black")
        self.Menu1.place(x=0,y=100,relwidth=1,height=730) 
        
        Frame1_Cont1=LabelFrame( self.Menu1,relief=RIDGE,border=3,bg="#80B3FF")
        Frame1_Cont1.place(x=0,y=0,relwidth=1,height=725)  
        #====Frame Inventory==================================================================================================================================================================== 
        frame=Frame(Frame1_Cont1,bd=3,relief=RIDGE)
        frame.place(x=0,y=60,relwidth=1,height=660)
    
        title3=Label(Frame1_Cont1,text="INVENTORY",font=("goudy old style",15),bd=4,bg="#0f4d7d",fg="white")
        title3.place(x=0,y=0,relwidth=1,height=60)
        
        #====INVENTORY=====================================================================================================================================================================      
        scrolly=Scrollbar(frame,orient=VERTICAL)
        scrollx=Scrollbar(frame,orient=HORIZONTAL)
        self.Inventory=ttk.Treeview(frame,columns=("Item number","Department","Product_Name","Quantity","Category","Item_Description","Date_of_Purchase","Cost","price","Address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Inventory.yview)
        scrollx.config(command=self.Inventory.xview)
        
        #====table/column=================================================================================================================================================================== 
        self.Inventory.heading("Department",text="Department")
        self.Inventory.heading("Item number",text="Item number")
        self.Inventory.heading("Product_Name",text="Product_Name")
        self.Inventory.heading("Quantity",text="Quantity")
        self.Inventory.heading("Category",text="Category")
        self.Inventory.heading("Item_Description",text="Item_Description")
        self.Inventory.heading("Date_of_Purchase",text="Date_of_Purchase")
        self.Inventory.heading("Cost",text="Cost")
        self.Inventory.heading("price",text="Price")
        self.Inventory.heading("Address",text="Address")

        self.Inventory["show"]="headings"

        self.Inventory.column("Item number",width=150)
        self.Inventory.column("Department",width=150)
        self.Inventory.column("Product_Name",width=150)
        self.Inventory.column("Quantity",width=150)
        self.Inventory.column("Category",width=150)
        self.Inventory.column("Item_Description",width=150)
        self.Inventory.column("Date_of_Purchase",width=150)
        self.Inventory.column("Cost",width=150)
        self.Inventory.column("price",width=150)
        self.Inventory.column("Address",width=150)
        self.Inventory.pack(fill=BOTH,expand=True) 
        self.show_Int()
        
    #====Inventory=================================================================================================================================================================== 
    def show_Int(self):
        con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
        cur=con.cursor() 
        try:
            cur.execute("Select * from invent")
            rows=cur.fetchall()
            self.Inventory.delete(*self.Inventory.get_children())
            for row in rows:
                self.Inventory.insert('',END,values=rows)
        except Exception as ex:
         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
   
    #====Inventory===================================================================================================================================================================  
    def library(self):
        self.Menu2=LabelFrame(self.IMg,relief=RIDGE,border=3,bg="#191825",fg="black")
        self.Menu2.place(x=0,y=100,relwidth=1,height=730)
        
        Frame1_Cont2=LabelFrame( self.Menu2,relief=RIDGE,border=3,bg="#80B3FF")
        Frame1_Cont2.place(x=0,y=0,relwidth=1,height=725)
        
        #====Frame Book==================================================================================================================================================================== 
        frame_book=Frame(Frame1_Cont2,bd=3,relief=RIDGE)
        frame_book.place(x=0,y=60,relwidth=1,height=660)
        
        title6=Label(Frame1_Cont2,text="NSC \n\t\tINVENTORY LIBRARY\t\t\t",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title6.place(x=0,y=0,relwidth=1,height=60)
   
        #===LIBRARY IVENTORY=================================================================================================================================================================== 
        scrolly=Scrollbar(frame_book,orient=VERTICAL)
        scrollx=Scrollbar(frame_book,orient=HORIZONTAL)
        self.Inventory=ttk.Treeview(frame_book,columns=("Book Number","Title of Book","Type of Book","Quantity","Author","Department","Date of Purchase","Cost","Address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Inventory.yview)
        scrollx.config(command=self.Inventory.xview)

    #====Table/column=====================================================================================================================================================================    
        self.Inventory.heading("Book Number",text="Book Number")
        self.Inventory.heading("Title of Book",text="Title of Book")
        self.Inventory.heading("Type of Book",text="Type of Book")
        self.Inventory.heading("Quantity",text="Quantity")
        self.Inventory.heading("Author",text="Author")
        self.Inventory.heading("Department",text="Department")
        self.Inventory.heading("Date of Purchase",text="Date of Purchase")
        self.Inventory.heading("Cost",text="Cost")
        self.Inventory.heading("Address",text="Address")
        
        self.Inventory["show"]="headings"
 
        self.Inventory.column("Book Number",width=150)
        self.Inventory.column("Title of Book",width=150)
        self.Inventory.column("Type of Book",width=150)
        self.Inventory.column("Quantity",width=150)
        self.Inventory.column("Author",width=150)
        self.Inventory.column("Department",width=150)
        self.Inventory.column("Date of Purchase",width=150)
        self.Inventory.column("Cost",width=150)
        self.Inventory.column("Address",width=150)     
        self.Inventory.pack(fill=BOTH,expand=True) 
        self.show_linvt()
    #====Library=================================================================================================================================================================== 
    def show_linvt(self):
        con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
        cur=con.cursor() 
        try:
            cur.execute("Select * from library")
            rows=cur.fetchall()
            self.Inventory.delete(*self.Inventory.get_children())
            for row in rows:
                self.Inventory.insert('',END,values=rows)
        except Exception as ex:
         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
#==============================================================================================================================================================================  

    def Item(self):
        self.Menu3=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="#191825",fg="black")
        self.Menu3.place(x=0,y=100,relwidth=1,height=730)
        
        Frame1_Cont1=LabelFrame( self.Menu3,relief=RIDGE,border=3,bg="#80B3FF")
        Frame1_Cont1.place(x=0,y=0,relwidth=1,height=725)  
    
    #====Frame Borrower==================================================================================================================================================================== 
        frame_brw=Frame(Frame1_Cont1,bd=3,relief=RIDGE)
        frame_brw.place(x=0,y=60,relwidth=1,height=660)
    
    #====Title==================================================================================================================================================================== 

        title4 = Label(Frame1_Cont1,text="Item Receipt", font =("goudy old style", 20), bg= "#0f4d7d",bd=10, fg="White")
        title4.place(x=0,y=0,relwidth=1,height=60)
       
      
    #=================================================================================================================================================================== 
    #====BORROWER=================================================================================================================================================================== 
        
        scrolly=Scrollbar(frame_brw,orient=VERTICAL)
        scrollx=Scrollbar(frame_brw,orient=HORIZONTAL)
        self.Inventory=ttk.Treeview(frame_brw,columns=("Id","name","Course","gender","Item","quantity","date","contact_number"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Inventory.yview)
        scrollx.config(command=self.Inventory.xview)

    #====Table/Column=================================================================================================================================================================== 
        self.Inventory.heading("Id",text="Id")
        self.Inventory.heading("name",text="name")
        self.Inventory.heading("Course",text="Course")
        self.Inventory.heading("gender",text="gender")
        self.Inventory.heading("Item",text="Item")
        self.Inventory.heading("quantity",text="quantity")
        self.Inventory.heading("date",text="date")
        self.Inventory.heading("contact_number",text="contact_number") 

        self.Inventory["show"]="headings"

        self.Inventory.column("Id",width=150)
        self.Inventory.column("name",width=150)
        self.Inventory.column("Course",width=150)
        self.Inventory.column("gender",width=150)
        self.Inventory.column("Item",width=150)
        self.Inventory.column("quantity",width=150)
        self.Inventory.column("date",width=150)
        self.Inventory.column("contact_number",width=150)
        self.Inventory.pack(fill=BOTH,expand=True) 
        #self.Inventory.bind("<ButtonRelease-1>",self.get_data_borrow)
        self.show2()
             
    def show2(self):
        con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
        cur=con.cursor() 
        try:
            cur.execute("Select * from borrower")
            rows=cur.fetchall()
            self.Inventory.delete(*self.Inventory.get_children())
            for row in rows:
                self.Inventory.insert('',END,values=rows)
        except Exception as ex:
         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

  
#==========================================================================================================================================================================
    #====Item Rc=================================================================================================================================================================== 
    def book(self):
        self.Menu4=LabelFrame(self.IMg,relief=RIDGE,border=3,bg="#191825",fg="black")
        self.Menu4.place(x=0,y=100,relwidth=1,height=730)
            
        Frame1_Cont2=LabelFrame( self.Menu4,relief=RIDGE,border=3,bg="#80B3FF")
        Frame1_Cont2.place(x=0,y=0,relwidth=1,height=725)
        #====Frame Book Receipt==================================================================================================================================================================== 
        frame_RC=Frame(Frame1_Cont2,bd=3,relief=FLAT)
        frame_RC.place(x=0,y=60,relwidth=1,height=660)
        
        title5=Label(Frame1_Cont2,text="Book Receipt",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title5.place(x=0,y=0,relwidth=1,height=60)
    #====book Receipt=================================================================================================================================================================== 
        scrolly=Scrollbar(frame_RC,orient=VERTICAL)
        scrollx=Scrollbar(frame_RC,orient=HORIZONTAL)
        self.Inventory=ttk.Treeview(frame_RC,columns=("Id","name","Course","gender","Book","Item","contact_number","Date"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Inventory.yview)
        scrollx.config(command=self.Inventory.xview)

        self.Inventory.heading("Id",text="Id")
        self.Inventory.heading("name",text="name")
        self.Inventory.heading("Course",text="Course")
        self.Inventory.heading("gender",text="gender")
        self.Inventory.heading("Book",text="Book")
        self.Inventory.heading("Item",text="Item")
        self.Inventory.heading("contact_number",text="contact_number")
        self.Inventory.heading("Date",text="Date")
        self.Inventory["show"]="headings"

        self.Inventory.column("Id",width=150)
        self.Inventory.column("name",width=150)
        self.Inventory.column("Course",width=150)
        self.Inventory.column("gender",width=150)
        self.Inventory.column("Book",width=150)
        self.Inventory.column("Item",width=150)
        self.Inventory.column("contact_number",width=150)
        self.Inventory.column("Date",width=150)
        self.Inventory.pack(fill=BOTH,expand=True) 
        self.show_bkrc()
    #====BOOK Rc=================================================================================================================================================================== 
    def show_bkrc(self):
        con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
        cur=con.cursor() 
        try:
            cur.execute("Select * from book")
            rows=cur.fetchall()
            self.Inventory.delete(*self.Inventory.get_children())
            for row in rows:
                self.Inventory.insert('',END,values=rows)
        except Exception as ex:
         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
  
    def about(self):
        self.Menu5=LabelFrame(self.IMg,relief=RIDGE,border=3,bg="#191825",fg="black")
        self.Menu5.place(x=0,y=100,relwidth=1,height=730)
        
        lbl=Label(self.Menu5,text="\n\n\nInventory Management System is automated software system used to streamline various"
                  "\nstock control and order management task it helps to track and manage inventory "
                  "\nitem and it help to improve overall efficiency. Inventory management system"
                  "\nits also used for pre-operational check-up of materials, keeping track of every  "
                  "\nitem establishment with the use of this system it requires less effort is possible "
                  "\nin this day and age when innovation facilities within success and failure."
                  "\n\n\n"
                  "\nWe perform this study in Northern Samar Colleges to support staff and student to "
                  "\nmanage, to provide an accurate report, and to preserve the usability of materials "
                  "\nthat can be used by the next generation. When Inventory management is done"
                  "\nmanually it make take too much time and effort, with this study, we hope "
                  "\nto reduce the amount of manual effort associated with inventory."
                  "\n"
                  ,justify='center',font=("Baskerville Old Face",18),bg="#98E4FF",fg="#03001C")
        
        lbl.place(x=0,y=0,width=900,height=725) 
        about_us=Label(lbl,text="About",font=('Baskerville Old Face',80),fg="black",bg='#98E4FF')
        about_us.place(x=180,y=30,width=500,height=80)
        
        what=Label(lbl,text="What is Inventory Management System?",font=('Baskerville Old Face',25),fg="black",bg='#98E4FF')
        what.place(x=150,y=150,width=550,height=30)
        
        wahtis=Label(lbl,text="We conduct this study because:",font=('Baskerville Old Face',25),fg="black",bg='#98E4FF')
        wahtis.place(x=150,y=400,width=550,height=30)  
           
        Frame1_An=Frame(self.Menu5,relief='groove',border=5,bg="#0f4d7d")
        Frame1_An.place(x=900,y=0,width=390,height=725)
        
        self.im1=Image.open("images/Invent.jpg")
        self.im1=ImageTk.PhotoImage(self.im1)
        
        self.im2=Image.open("images/Inventory.jpg")
        self.im2=ImageTk.PhotoImage(self.im2)
        
        self.im3=Image.open("images/ng.png")
        self.im3=ImageTk.PhotoImage(self.im3)
        
        self.lbl_change_img=Label(Frame1_An,bg="white")
        self.lbl_change_img.place(x=0,y=0,height=715,width=380)     
        self.animate()
        
    def animate(self):
        self.im=self.im1
        self.im1=self.im2
        self.im2=self.im3
        self.im3=self.im
        self.lbl_change_img.config(image=self.im)
        self.lbl_change_img.after(3000,self.animate)       
               
    def exiter(self):
        if messagebox.askyesno("Confirm","Do you Realy Want to Exit?",parent=self.root):
                self.root.destroy()
  
   
    
    
if __name__=="__main__":
    root =Tk()
    obj=Nscisuser(root)
    root.mainloop()
