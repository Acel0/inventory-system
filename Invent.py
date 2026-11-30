from tkcalendar import*
from tkinter import messagebox
from tkinter import*
import tkinter as tk
from tkinter import Tk
from tkinter import ttk,messagebox
from PIL import Image,ImageTk
from datetime import datetime
from time import strftime 
import mysql.connector
import qrcode
from resizeimage import resizeimage
import tempfile
from tkinter import scrolledtext as st
import os

class Nscis:
    def __init__(self, root):
        self.root=root
        self.root.geometry("1925x1025+0+0")
        self.root.title("Inventory Management System")
        self.root.config(bg="lightblue")
        self.root.focus_force()
#================================================================================================================================================================= ================================================================       
    
    #======================================================================================================================================================================================================================================================================================================================================================================================================================================================
   
        Menu=LabelFrame(self.root,relief=RIDGE,border=5,bg="#191825")
        Menu.place(x=0,y=0,width=230,height=1055) 
         
        self.IMg=LabelFrame(self.root,relief=RIDGE,border=5,bg="silver")
        self.IMg.place(x=230,y=0,width=1690,height=1055)
        
        cont=LabelFrame(self.IMg,relief=RIDGE,border=1,bg="steel blue")
        cont.place(x=0,y=100,width=1120,height=845)
        
        tandds=LabelFrame(self.IMg,relief=RIDGE,border=1,bg="steel blue")
        tandds.place(x=1120,y=100,width=560,height=845)
        
        cont3=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        cont3.place(x=0,y=0,relwidth=1,height=100)
        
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
#========================================HOMEPAGE========================================================================================================================= ================================================================          
    #=====================================BUTTON============================================================================================================================ ================================================================       
      
        self.homepage=PhotoImage(file="images/homepage.png") 
        self.btn_homepage=Button(LeftMenu,text="Homepage",image=self.homepage,command=lambda:self.homepage21(),compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        self.btn_homepage.place(x=0,y=225,height=65,relwidth=1)
      
        self.icon_Invt=PhotoImage(file="images/Invt.png") 
        self.btn_INVENTORY=Button(LeftMenu,text="Inventory",image=self.icon_Invt,command=lambda:self.inventory(),compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        self.btn_INVENTORY.place(x=0,y=290,height=65,relwidth=1)
        
        self.icon_lib=PhotoImage(file="images/lib.png")
        self.btn_Library=Button(LeftMenu,text="Library",command=lambda:self.library(),image=self.icon_lib,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        self.btn_Library.place(x=0,y=355,height=65,relwidth=1)
    
       
        self.icon_list=PhotoImage(file="images/list.png")
        self.btn_List=Button(LeftMenu,text="Item List",command=lambda:self.Item(),image=self.icon_list,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        self.btn_List.place(x=0,y=420,height=65,relwidth=1)
      
        
        self.icon_qr=PhotoImage(file="images/qr2.png")
        self.btn_Qr=Button(LeftMenu,text="QR Code",command=lambda:self.Qr_code(),image=self.icon_qr,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        self.btn_Qr.place(x=0,y=485,height=65,relwidth=1)
       
        self.icon_about=PhotoImage(file="images/about.png")
        self.btn_About=Button(LeftMenu,text="About",justify=CENTER,command=lambda:self.about(),image=self.icon_about,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='green')
        self.btn_About.place(x=0,y=550,height=65,relwidth=1)
     
        self.icon_exit=PhotoImage(file="images/exit.gif")
        btn_exit=Button(LeftMenu,text="Exit",justify=CENTER,command=lambda:self.exiter(),image=self.icon_exit,compound= LEFT,padx=1, anchor="w",font=("times new roman",16,"bold"),bg="silver",bd=5,cursor="hand2",activebackground='red')
        btn_exit.place(x=0,y=615,height=65,relwidth=1)        
#===================LOGIN FRAME============================================================================================================================================== ================================================================       
    #================================================================================================================================================================= ================================================================       

#================================================================================================================================================================= ================================================================       
    #================================================================================================================================================================= ================================================================       
            
        self.nsc=Image.open("images/nscis.png")
        self.nsc=self.nsc.resize((1117,842))
        self.nsc=ImageTk.PhotoImage(self.nsc)
        lbl_nsc=Label(cont,image=self.nsc,bg="black")
        lbl_nsc.place(x=0,y=0,height=842,width=1117)
        
        title4=Label(LeftMenu,text="MENU",font=("goudy old style",30),bg="#1f2e3a",fg="WHITE")
        title4.place(x=0,y=155,relwidth=1,height=70,bordermode=OUTSIDE)
            
        footer=LabelFrame(self.IMg,bg="#80B3FF",bd=5,relief=RIDGE)
        footer.place(x=0,y=945,relwidth=1,height=100)
        lbl_footer= Label (footer,justify=CENTER,text="\t\t\t\t\t\t\t\t Inventory Management System \n \t\t\t\t\t\t\t\t Northern Samar Colleges\n \t\t\t\t\t\t\t\t Develope by KJJ'S",font =("times new roman", 15,"bold"), bg= "#4d636d", bd=5,fg="white",anchor="w",padx=1)
        lbl_footer.place(y=0,x=0,relwidth=1,height=90)  
   
       
        self.label=Label(tandds,font=("goudy old style",20),bg= "white", bd=5,)
        self.label.place(x=0,y=0, height=100, width=555)
        self.my_time_page()
         
    def my_time_page(self):
        time_string=strftime('Time:''%H:%M:%S %p \n  Date:%x  \n Day: %A')
        self.label.config(text=time_string)
        self.label.after(1000,self.my_time_page) 
   
        
#================================================================================================================================================================= ================================================================         
    #====INVENTORY=======================================================================================================================================================================================================================
    def time_inventory(self):
        time_string=strftime('Time:''%H:%M:%S %p \t  Date:%x  \t Day: %A')
        self.label2.config(text=time_string)
        self.label2.after(1000,self.time_inventory) 
    def inventory(self):     
        self.Menu1=LabelFrame(self.IMg,relief=RIDGE,border=0,bg="#191825",fg="black")
        self.Menu1.place(x=0,y=100,relwidth=1,height=845)    
#================================================================================================================================================================= ================================================================         
    #====Content========================================================================================================================================================================================================================
        self.var_Item_number=StringVar()
        self.var_Department=StringVar()
        self.var_P_Name=StringVar()
        self.var_itemU=StringVar()
        self.var_Category=StringVar()
        self.var_Cost=StringVar()
        self.var_Price=StringVar()  
        self.var_Item_Description=StringVar()
        self.var_date_of_purchase =StringVar()
        self.var_address=StringVar()

        self.var_Ide=StringVar()
        self.var_name=StringVar()
        self.var_Course=StringVar()
        self.var_gender=StringVar()
        self.var_item=StringVar()
        self.var_quantity=StringVar()
        self.var_date=StringVar()
        self.var_contact_number=StringVar() 
#================================================================================================================================================================= ================================================================       
    #========LABEL AND FRAME========================================================================================================================================================= ================================================================       
            
        Frame1_Cont=LabelFrame(self.Menu1,relief=RIDGE,border=2,bg="steel blue")
        Frame1_Cont.place(x=0,y=0,width=820,height=845)

        Frame1_Cont1=LabelFrame(self.Menu1,relief=RIDGE,border=3,bg="#80B3FF")
        Frame1_Cont1.place(x=820,y=0,width=860,height=845)
       
        Frame1_Cont2=LabelFrame(Frame1_Cont,relief=RIDGE,border=1,bg="#80B3FF")
        Frame1_Cont2.place(x=0,y=55,relwidth=1,height=425)

        Frame2_Cont2=LabelFrame(Frame1_Cont,relief=RIDGE,border=1,bg="#80B3FF")
        Frame2_Cont2.place(x=0,y=480,relwidth=1,height=360)

        Frame3_btn=LabelFrame(Frame1_Cont2,relief=RIDGE,border=1,bg="#FFDBC3")
        Frame3_btn.place(x=0,y=300,relwidth=1,height=55)

        Frame3_btn2=LabelFrame(Frame2_Cont2,relief=RIDGE,border=1,bg="#FFDBC3")
        Frame3_btn2.place(x=0,y=250,relwidth=1,height=55)
        
        title2=Label(Frame1_Cont2,text="INVENTORY",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title2.place(x=0,y=0,relwidth=1,height=50) 
        
        Frame1_Cont5=LabelFrame(Frame1_Cont,relief=RIDGE,border=1,bg="#80B3FF")
        Frame1_Cont5.place(x=5.5,y=5,width=690,height=45)
        
        Cont5=LabelFrame(Frame1_Cont1,relief=RIDGE,border=1,bg="#80B3FF")
        Cont5.place(x=0,y=5,relwidth=1,height=45)
        
        self.label2=Label(Frame1_Cont5,font=("goudy old style",20),bg= "white", bd=5,)
        self.label2.place(x=0,y=0,height=50,relwidth=1) 
        self.time_inventory()
    #====ID==============================================================================================================================================================================       
        lbl_ID = Label(Frame1_Cont2, text="Item Number", font=("goudy old style", 15), bg="silver")
        lbl_ID.place(x=20,y=60,height=40,width=150)
        txt_ID = Entry(Frame1_Cont2, textvariable=self.var_Item_number, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_ID.place(x=180,y=60,height=40,width=160)
    #====Department=======================================================================================================================================================================       
        lbl_Department = Label(Frame1_Cont2, text=" Department", font=("goudy old style", 15), bg="Silver")
        lbl_Department.place(x=20,y=105,width=150,height=40)
        txt_Department =ttk.Combobox(Frame1_Cont2,state="readonly",textvariable=self.var_Department, justify=CENTER,font=("goudy old style", 15),values=("SELECT","IT","HM","BEED","BSED","BSOA"))
        txt_Department.place(x=180,y=105,height=40,width=160)   
        txt_Department.current(0)
            
    #===P_Name ==============================================================================================================================================================================   
        lbl_P_Name = Label(Frame1_Cont2, text="Product_Name", font=("goudy old style", 15), bg="silver")
        lbl_P_Name.place(x=20,y=150,height=40,width=150)
        txt_P_Name =Entry(Frame1_Cont2,textvariable=self.var_P_Name, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_P_Name.place(x=180,y=150,height=40,width=160)
        
    #===Quantity============================================================================================================================================================================= 
        lbl_Quantity = Label(Frame1_Cont2, text="Quantity", font=("goudy old style", 15), bg="silver")
        lbl_Quantity.place(x=20,y=195,height=40,width=150)
        txt_Quantity = Entry(Frame1_Cont2, textvariable=self.var_itemU, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_Quantity.place(x=180,y=195,height=40,width=160)
    #====Category============================================================================================================================================================================== 
        lbl_Category = Label(Frame1_Cont2, text="Category", bd=5, font=("goudy old style", 15), bg="silver")
        lbl_Category.place(x=20,y=240,height=40,width=150)
        txt_Category = Entry(Frame1_Cont2, textvariable=self.var_Category, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_Category.place(x=180,y=240,height=40,width=160)
    #====Item_Description============================================================================================================================================================================== 
        lbl_Item_Description = Label(Frame1_Cont2, text="Item_Description", font=("goudy old style", 15), bg="silver")
        lbl_Item_Description.place(x=350,y=60,height=40,width=150)
        txt_Item_Description = Entry(Frame1_Cont2, textvariable=self.var_Item_Description, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_Item_Description.place(x=510,y=60,height=40,width=160)     
    #====Date_of_Purchase======================================================================================================================================================================== 
        lbl_Date_of_Purchase = Label(Frame1_Cont2, text="Date_of_Purchase", font=("goudy old style", 15), bg="silver")
        lbl_Date_of_Purchase.place(x=350,y=105,height=40,width=152)
        self.txt_Date_of_Purchase=Entry(Frame1_Cont2,textvariable=self.var_date_of_purchase, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        self.txt_Date_of_Purchase.place(x=510,y=105,height=40,width=160)
        self.txt_Date_of_Purchase.insert(0,'choose Date')
        self.txt_Date_of_Purchase.bind("<1>",self.calendar)
       
    #====Cost==============================================================================================================================================================================      
        lbl_Cost = Label(Frame1_Cont2, text=" Cost", font=("goudy old style", 15), bg="silver")
        lbl_Cost.place(x=350,y=150,height=40,width=150)
        txt_Cost = Entry(Frame1_Cont2, textvariable=self.var_Cost, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_Cost.place(x=510,y=150,height=40,width=160)
    #====Price==============================================================================================================================================================================      
        lbl_Price = Label(Frame1_Cont2, text="Price", font=("goudy old style", 15), bg="silver")
        lbl_Price.place(x=350,y=195,height=40,width=150)
        txt_Price = Entry(Frame1_Cont2, textvariable=self.var_Price, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_Price.place(x=510,y=195,height=40,width=160)        
    #====Address============================================================================================================================================================================== 
        lbl__Address = Label(Frame1_Cont2, text="Address", font=("goudy old style", 15), bg="silver")
        lbl__Address.place(x=350,y=240,height=40,width=150)
        self.txt_address=tk.Entry(Frame1_Cont2,textvariable=self.var_address,font=("goudy old style",15),bd=5,bg="lightyellow")
        self.txt_address.place(x=510,y=240,height=40,width=160) 
    #====Person Incharge============================================================================================================================================================================== 
        title = Label(Frame2_Cont2,text="Item Receipt", font =("goudy old style", 20), bg= "#0f4d7d",bd=10, fg="White")
        title.place(x=0,y=0,relwidth=1,height=50)
    #====ID============================================================================================================================================================================== 
        lbl_ID = Label(Frame2_Cont2, text="Id", font=("goudy old style", 15), bg="silver")
        lbl_ID.place(x=20,y=60,height=40,width=150)
        txt_ID = Entry(Frame2_Cont2, textvariable=self.var_Ide, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_ID.place(x=180,y=60,height=40,width=160)
    #====name============================================================================================================================================================================== 
        lbl_name = Label(Frame2_Cont2, text="name", font=("goudy old style", 15), bg="silver")
        lbl_name.place(x=20,y=105,height=40,width=150)
        txt_name = Entry(Frame2_Cont2, textvariable=self.var_name, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_name.place(x=180,y=105,height=40,width=160)
    #====gender============================================================================================================================================================================== 
        lbl_gender = Label(Frame2_Cont2, text="gender", font=("goudy old style", 15), bg="silver")
        lbl_gender.place(x=20,y=150,height=40,width=150)
        txt_gender=ttk.Combobox(Frame2_Cont2,state="readonly",textvariable=self.var_gender,justify=CENTER,font=("goudy old style",15),values=("SELECT","MALE","FEMALE"))
        txt_gender.place(x=180,y=150,height=40,width=160)
        txt_gender.current(0)        
    #====Course==============================================================================================================================================================================         
        lbl_Course = Label(Frame2_Cont2, text="Course", font=("goudy old style", 15), bg="silver", fg="black")
        lbl_Course.place(x=20,y=195,height=40,width=150)
        txt_Course = ttk.Combobox(Frame2_Cont2,state="readonly",textvariable=self.var_Course, justify=CENTER, font=("goudy old style", 15),values=("SELECT","IT","HM","BEED","BSED","BSOA"))
        txt_Course.place(x=180,y=195,height=40,width=160)
        txt_Course.current(0)
    #====Date==============================================================================================================================================================================    
        lbl_date = Label(Frame2_Cont2, text="date", font=("goudy old style", 15), bg="silver", fg="black")
        lbl_date.place(x=350,y=60,height=40,width=150)
        self.txt_date = Entry(Frame2_Cont2, textvariable=self.var_date, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        self.txt_date.place(x=510,y=60,height=40,width=160)
        self.txt_date.insert(0,'choose Date')
        self.txt_date.bind("<1>",self.calendar1)
    #====Item==============================================================================================================================================================================    
        lbl_Item = Label(Frame2_Cont2, text="Item", font=("goudy old style", 15), bg="silver", fg="black")
        lbl_Item.place(x=350,y=105,height=40,width=150)
        txt_Item = Entry(Frame2_Cont2, textvariable=self.var_item, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_Item.place(x=510,y=105,height=40,width=160)
    #====contact_number============================================================================================================================================================================== 
        lbl_contact_number = Label(Frame2_Cont2, text="contact_number", font=("goudy old style", 15), bg="silver")
        lbl_contact_number.place(x=350,y=150,height=40,width=150)
        txt_contact_number = Entry(Frame2_Cont2, textvariable=self.var_contact_number, justify=CENTER, font=("goudy old style", 15), bd=5, bg="lightyellow")
        txt_contact_number.place(x=510,y=150,height=40,width=160)
    #====Quantity============================================================================================================================================================================== 
        lbl_Quantity=Label(Frame2_Cont2,text="Quantity",font=("goudy old style",15),bg="silver")
        lbl_Quantity.place(x=350,y=195,height=40,width=150)
        txt_Quantity=Entry(Frame2_Cont2,textvariable=self.var_quantity,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Quantity.place(x=510,y=195,height=40,width=160)
    #====BUTTON1 Inventory=========================================================================================================================================================================================        
        btn_add=Button(Frame3_btn,text="Add",command=self.add,justify=CENTER,font=("goudy old style",15),bd=5,bg="#2196f3",fg="black",cursor="hand2").place(x=0,y=0,height=55,width=172)
        btn_Update=Button(Frame3_btn,text="Update",command=self.updates,font=("goudy old style",15),bd=5,bg="#4caf50",fg="black",cursor="hand2").place(x=172,y=0,height=55,width=172)
        btn_Delete=Button(Frame3_btn,text="Delete",command=self.delete,font=("goudy old style",15),bd=5,bg="#f44336",fg="black",cursor="hand2").place(x=344,y=0,height=55,width=172)
        btn_Clear=Button(Frame3_btn,text="Clear",command=self.clear,font=("goudy old style",15),bd=5,bg="#607d8b",fg="black",cursor="hand2").place(x=517,y=0,height=55,width=170)
    #====BUTTON2 Borrower========================================================================================================================================================================================= 
        btn_save=Button(Frame3_btn2,text="Save",command=self.save,justify=CENTER,font=("goudy old style",15),bd=5,bg="#2196f3",fg="black",cursor="hand2").place(x=0,y=0,height=55,width=172)
        btn_Update=Button(Frame3_btn2,text="Update",command=self.update2,font=("goudy old style",15),bd=5,bg="#4caf50",fg="black",cursor="hand2").place(x=172,y=0,height=55,width=172)
        btn_Delete=Button(Frame3_btn2,text="Delete",command=self.delete2,font=("goudy old style",15),bd=5,bg="#f44336",fg="black",cursor="hand2").place(x=344,y=0,height=55,width=172)
        btn_Clear=Button(Frame3_btn2,text="Clear",command=self.clear2,font=("goudy old style",15),bd=5,bg="#607d8b",fg="black",cursor="hand2").place(x=517,y=0,height=55,width=170)
    #====Frame Inventory==================================================================================================================================================================== 
        label25=Label(Cont5,font=("goudy old style",20),bg= "white", bd=5,text="DATA INPUT",)
        label25.place(x=0,y=0,height=45,relwidth=1)     
        frame=Frame(Frame1_Cont1,bd=1,relief=RIDGE)
        frame.place(relwidth=1,height=350,y=55)
    #====Frame Borrower==================================================================================================================================================================== 
        frame_brw=Frame(Frame1_Cont1,bd=2,relief=RIDGE)
        frame_brw.place(y=500,relwidth=1,height=340)
    #data_rowORY=====================================================================================================================================================================      
        scrolly=Scrollbar(frame,orient=VERTICAL)
        scrollx=Scrollbar(frame,orient=HORIZONTAL)
        self.data_row=ttk.Treeview(frame,columns=("Item_number","department","product_name","quantity","category","item_description","date_of_purchase","cost","price","address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.data_row.yview)
        scrollx.config(command=self.data_row.xview)
    #Heading=================================================================================================================================================================== 
        self.data_row.heading("Item_number",text="Item number")
        self.data_row.heading("department",text="Department")
        self.data_row.heading("product_name",text="Product_Name")
        self.data_row.heading("quantity",text="Quantity")
        self.data_row.heading("category",text="Category")
        self.data_row.heading("item_description",text="Item_description")
        self.data_row.heading("date_of_purchase",text="Date_of_purchase")
        self.data_row.heading("cost",text="Cost")
        self.data_row.heading("price",text="Price")
        self.data_row.heading("address",text="Address")
        self.data_row["show"]="headings"
    #Column=================================================================================================================================================================== 
        self.data_row.column("Item_number",width=150)
        self.data_row.column("department",width=150)
        self.data_row.column("product_name",width=150)
        self.data_row.column("quantity",width=150)
        self.data_row.column("category",width=150)
        self.data_row.column("item_description",width=150)
        self.data_row.column("date_of_purchase",width=150)
        self.data_row.column("cost",width=150)
        self.data_row.column("price",width=150)
        self.data_row.column("address",width=150)
        self.data_row.pack(fill=BOTH,expand=2)  # pyright: ignore[reportArgumentType]
        self.data_row.bind("<ButtonRelease-1>",self.get_data_invent) # pyright: ignore[reportArgumentType, reportCallIssue]
        self.show()
  
    #====BORROWER=================================================================================================================================================================== 
        
        scrolly=Scrollbar(frame_brw,orient=VERTICAL)
        scrollx=Scrollbar(frame_brw,orient=HORIZONTAL)
        self.Inventory=ttk.Treeview(frame_brw,columns=("Id","name","course","gender","item","quantity","date","contact_number"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Inventory.yview)
        scrollx.config(command=self.Inventory.xview)
    #====Heading=================================================================================================================================================================== 
        self.Inventory.heading("Id",text="ID")
        self.Inventory.heading("name",text="Name")
        self.Inventory.heading("course",text="Course")
        self.Inventory.heading("gender",text="Gender")
        self.Inventory.heading("item",text="Item")
        self.Inventory.heading("quantity",text="quantity")
        self.Inventory.heading("date",text="Date")
        self.Inventory.heading("contact_number",text="Contact_number")
        self.Inventory["show"]="headings"
    #====Column=================================================================================================================================================================== 
        self.Inventory.column("Id",width=150)
        self.Inventory.column("name",width=150)
        self.Inventory.column("course",width=150)
        self.Inventory.column("gender",width=150)
        self.Inventory.column("item",width=150)
        self.Inventory.column("quantity",width=150)
        self.Inventory.column("date",width=150)
        self.Inventory.column("contact_number",width=150)
        self.Inventory.pack(fill=BOTH,expand=2)  # type: ignore
        self.Inventory.bind("<ButtonRelease-1>",self.get_data_borrow)
        self.show2()
#===================================================================================================================================================================================================================================              
    #====Declaration====================================================================================================================================================================== 
    def add(self):  
        try:
            if self.var_Item_number.get()=="":
              messagebox.showerror('error','All field most required',parent=self.root)
            else:
                cnx=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                cur=cnx.cursor(prepared=True) 
                cur.execute("SELECT * FROM `invent` WHERE Item_number=%s",(self.var_Item_number.get(),))
                row=cur.fetchone()
                if row!=None:
                 row=messagebox.showerror("ERROR","Sorry Try Again\n This number Already Asign")
                else:
                        cur.execute('insert into invent VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)',(
                                                                   self.var_Item_number.get(),
                                                                   self.var_Department.get(),
                                                                   self.var_P_Name.get(),
                                                                   self.var_itemU.get(),
                                                                   self.var_Category.get(),
                                                                   self.var_Item_Description.get(),
                                                                   self.var_date_of_purchase.get(),
                                                                   self.var_Cost.get(),
                                                                   self.var_Price.get(), 
                                                                   self.txt_address.get(),   
                                                                                                                   
                                                                   )) 
                        cnx.commit()  
                        messagebox.showinfo('success','Data inserted',parent=self.root) 
                        self.clear()
                        self.show()           
        except Exception as ex:
         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
         
    def show(self):
        try:
            con = mysql.connector.connect(user="root", host="localhost", password="Kipes182002", database="capstone")
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM invent")
                rows = cur.fetchall()
                self.data_row.delete(*self.data_row.get_children())
                for row in rows:
                 self.data_row.insert('', 'end', values=rows)
            except Exception as ex:
             messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
         if con.is_connected():
            con.close()
            
    def get_data_invent(self,event=""):
        f=self.data_row.focus()
        data_row=(self.data_row.item(f))
        rows=data_row['values']
        self.var_Item_number.set(rows[0]),
        self.var_Department.set(rows[1]),
        self.var_P_Name.set(rows[2]),
        self.var_itemU.set(rows[3]),
        self.var_Category.set(rows[4]),
        self.var_Item_Description.set(rows[5]),
        self.var_date_of_purchase.set(rows[6]),
        self.var_Cost.set(rows[7]),
        self.var_Price.set(rows[8]),
        self.txt_address.insert(END,rows[9])
               
    def save(self):
        con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
        cursor=con.cursor()  
        try:
            if self.var_Ide.get()=="":
                messagebox.showerror('error','All field most required',parent=self.root)
            else:
                cursor.execute("SELECT * FROM capstone.borrower WHERE Id=%s",(self.var_Ide.get(),))
                row=cursor.fetchone()
                if row!=None:
                 row=messagebox.showerror("ERROR","Sorry Try Again\n This number Already Asign")
                else:
                         cursor=con.cursor()
                         messagebox.showinfo('success','Data inserted',parent=self.root)   
                         cursor.execute("INSERT INTO `borrower`value(%s,%s,%s,%s,%s,%s,%s,%s)",(
                                self.var_Ide.get(),
                                self.var_name.get(),
                                self.var_Course.get(),
                                self.var_gender.get(),
                                self.var_item.get(),
                                self.var_quantity.get(),
                                self.var_date.get(),
                                self.var_contact_number.get(),       
                             ))  
                         con.commit()
                         self.show2()
                         self.clear2()    
        except Exception as ex:
                messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
                
    def show2(self):
        con = mysql.connector.connect(user="root", host="localhost", password="Kipes182002", database="capstone")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM borrower")
            rows = cur.fetchall()
            self.Inventory.delete(*self.Inventory.get_children())
            for row in rows:
                self.Inventory.insert('', 'end', values=rows)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
           if con.is_connected():
                con.close()
                
    def get_data_borrow(self,ev):
        b=self.Inventory.focus()
        content=(self.Inventory.item(b))
        row=content["values" ]
        self.var_Ide.set(row[0]),
        self.var_name.set(row[ 1]),
        self.var_Course.set(row[ 2]), 
        self.var_gender.set(row[3 ]),
        self.var_item.set(row[ 4]),  
        self.var_quantity.set(row[ 5]), 
        self.var_date.set(row[ 6]), 
        self.var_contact_number.set(row[7])

    def updates(self):
        if self.var_Item_number.get()=="":
         messagebox.showerror("Error","Please select data you want to Update",parent=self.root)
        else:
             try:
                 row=messagebox.askyesno("Confirm","Do you Realy Want to Update?",parent=self.root)  
                  
                 conn=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                 cur=conn.cursor() 
                 cur.execute('update invent set department=%s,product_name=%s,quantity=%s,category=%s,item_description=%s,date_of_purchase=%s,cost=%s,price=%s,address=%s where item_number=%s',(
                                                        self.var_Department.get(), 
                                                        self.var_P_Name.get(), 
                                                        self.var_itemU.get(), 
                                                        self.var_Category.get(), 
                                                        self.var_Item_Description.get(),
                                                        self.var_date_of_purchase.get(), 
                                                        self.var_Cost.get(), 
                                                        self.var_Price.get(), 
                                                        self.var_address.get(),
                                                        self.var_Item_number.get(),
                                                        ))
                 conn.commit()
                 self.show()
                 self.clear()
             except Exception as ex:
               messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
             finally:
              if conn.is_connected():
                conn.close()
                        
    def update2(self):
        if self.var_Ide.get()=="":
         messagebox.showerror("Error", "Please select First Record to update", parent=self.root)
        else:
            try:
                row=messagebox.askyesno("Confirm","Do you Realy Want to Update?",parent=self.root)      
               
                con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                sor=con.cursor()  
                sor.execute('Update borrower set name=%s,course=%s,gender=%s,item=%s,quantity=%s,date=%s,contact_number=%s where Id=%s',(
                                                self.var_name.get(), 
                                                self.var_Course.get(), 
                                                self.var_gender.get(), 
                                                self.var_item.get(),
                                                self.var_quantity.get(), 
                                                self.var_date.get(),
                                                self.var_contact_number.get(),
                                                self.var_Ide.get(),
                                                ))
                con.commit()  
                self.show2() 
                self.clear2()
                
            except Exception as ex:
             messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
            finally:
             if con.is_connected():
                con.close()                        
                
    def delete2(self):
        if self.var_Ide.get()=="":
         messagebox.showwarning("Error", "Please select First Record to Delete", parent=self.root)
        else:
                try:    
                    row=messagebox.askyesno('Warning',"Do you really want to delete this data?",parent=self.root)
                    if row>0: 
                             con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                             cur=con.cursor() 
                             query="delete from borrower where Id=%s"
                             value=(self.var_Ide.get(),)
                             cur.execute(query,value)
                             self.show2()
                             con.commit()
                             messagebox.showinfo("delete","Data delete Successfully")
                             self.clear2()
                except Exception as ex:
                 messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
                 con.commit()
        
    def clear2(self):
                self.var_Ide.set(""),
                self.var_name.set(""),
                self.var_gender.set("SELECT"),
                self.var_Course.set("SELECT"),
                self.var_item.set(""),
                self.var_quantity.set(""),
                self.var_date.set("choose Date"),
                self.var_contact_number.set(""),
                self.show2()
                                       
    def delete(self):
        if self.var_Item_number.get()=="":
         messagebox.showwarning('Error!','Please select data you want to Delete',parent=self.root)
        else:
                try:    
                    row=messagebox.askyesno('Delete',"Do youreally want to delete this data?",parent=self.root)
                    if row>0: 
                             con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                             cur=con.cursor() 
                             query="delete from invent where Item_number=%s"
                             value=(self.var_Item_number.get(),)
                             cur.execute(query,value)
                             con.commit()
                             self.show()
                             messagebox.showinfo("delete","Data delete Successfully")
                             self.clear()
                except Exception as ex:
                         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

    def clear(self):
                  self.var_Item_number.set(""),
                  self.var_P_Name.set(""),
                  self.var_Department.set("SELECT")
                  self.var_itemU.set(""),
                  self.var_Category.set(""),
                  self.var_Cost.set(""),
                  self.var_Price.set(""),
                  self.var_Item_Description.set(""),
                  self.var_date_of_purchase.set("choose Date"),
                  self.var_address.set("")
#================================================================================================================================================================= ================================================================         
    #====LIBRARY=================================================================================================================================================================== 
    def time(self):
        time_string=strftime('Time:''%H:%M:%S %p \t  Date:%x  \t Day: %A')
        self.label2.config(text=time_string)
        self.label2.after(1000,self.time) 
    def library(self):
        self.Menu2=LabelFrame(self.IMg,relief=RIDGE,border=1,bg="#191825",fg="black")
        self.Menu2.place(x=0,y=100,relwidth=1,height=844)
    #====Content===================================================================================================================================================================
        self.var_booknumber=StringVar()
        self.var_Tob=StringVar()
        self.var_Tyob=StringVar()
        self.var_Quantity=StringVar()
        self.var_Author=StringVar()
        self.var_Department=StringVar()
        self.var_date_purchase=StringVar()
        self.var_Cost=StringVar()
        self.var_Address=StringVar()


        self.var_Ide=StringVar()
        self.var_Name=StringVar()
        self.var_Course=StringVar()
        self.var_Gender=StringVar()
        self.var_Book=StringVar()
        self.var_Item=StringVar()
        self.var_Contact_number=StringVar()
        self.var_Date=StringVar()
        
        self.var_Dates=StringVar()
        self.var_times=StringVar()
 #================================================================================================================================================================= ================================================================       
    #==========LABEL AND FRAME======================================================================================================================================================= ================================================================       
    
        fra=LabelFrame(self.Menu2,relief=RIDGE,border=3,bg="#75C2F6")
        fra.place(x=903,y=0,width=775,height=500)

        Frame1=LabelFrame(self.Menu2,relief=RIDGE,border=5,bg="#75C2F6")
        Frame1.place(x=0,y=0,width=780,height=500)

        Frame1_Cont=LabelFrame(Frame1,relief=RIDGE,border=1,bg="#80B3FF")
        Frame1_Cont.place(x=15,y=150,width=670,height=280)
        
        Frame1_Cont5=LabelFrame(Frame1,relief=RIDGE,border=1,bg="#80B3FF")
        Frame1_Cont5.place(x=15,y=95,width=670,height=50)

        Frame2_Cont2=LabelFrame(fra,relief=RIDGE,border=1,bg="#80B3FF")
        Frame2_Cont2.place(x=35,y=100,width=500,height=280)

        Frame3_btn=LabelFrame(Frame1,relief=RIDGE,border=1,bg="#75C2F6")
        Frame3_btn.place(x=0,y=440,relwidth=1,height=50)

        Frame3_btn2=LabelFrame(fra,relief=RIDGE,border=1,bg="#75C2F6")
        Frame3_btn2.place(x=0,y=440,relwidth=1,height=50)

        lbl=LabelFrame(Frame1,relief=RIDGE,border=5,bg="#191825")
        lbl.place(x=0,y=0,relwidth=1,height=90)

        lbl2=LabelFrame(fra,relief=RIDGE,border=5,bg="#191825")
        lbl2.place(x=0,y=0,relwidth=1,height=90)
    #====Title=====================================================================================================================================================================
        title5=Label(lbl,text="NSC \n\t\tINVENTORY LIBRARY\t\t\t",font=("goudy old style",15),bg="#0f4d7d",fg="white").place(x=0,y=0,relwidth=1,height=80)
        title=Label(lbl2,text="Book Receipt",font=("goudy old style",15),bg="#0f4d7d",fg="white").place(x=0,y=0,relwidth=1,height=80)
    #====Date And Time==============================================================================================================================================================================                 
        self.label2=Label(Frame1_Cont5,font=("goudy old style",20),bg= "white", bd=5,)
        self.label2.place(x=0,y=0,height=50,relwidth=1) 
        self.time()   
    #====Book Number==============================================================================================================================================================================       
        lbl_Book=Label( Frame1_Cont,text="Book Number",font=("goudy old style",15),bg="silver")
        lbl_Book.place(x=10,y=15,height=40,width=150)
        txt_Book=Entry( Frame1_Cont,textvariable=self.var_booknumber,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Book.place(x=170,y=15,height=40,width=150)
    #====Title of Book=======================================================================================================================================================================       
        lbl_Title=Label( Frame1_Cont,text=" Title of Book",font=("goudy old style",15),bg="Silver")
        lbl_Title.place(x=10,y=65,width=150,height=40)
        txt_Title=Entry( Frame1_Cont,textvariable=self.var_Tob,justify=CENTER,font=("goudy old style",15),bg="lightyellow",bd=5)
        txt_Title.place(x=170,y=65,height=40,width=150)       
    #====Type of Book ==============================================================================================================================================================================   
        lbl_Type=Label( Frame1_Cont,text="Genre",font=("goudy old style",15),bg="silver")
        lbl_Type.place(x=10,y=115,height=40,width=150)
        txt_Type=Entry( Frame1_Cont,textvariable=self.var_Tyob,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Type.place(x=170,y=115,height=40,width=150)
    #====Quantity============================================================================================================================================================================= 
        lbl_Quantity=Label( Frame1_Cont,text="Quantity",font=("goudy old style",15),bg="silver")
        lbl_Quantity.place(x=10,y=165,height=40,width=150)
        txt_Quantity=Entry( Frame1_Cont,textvariable=self.var_Quantity,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Quantity.place(x=170,y=165,height=40,width=150)
    #====Author============================================================================================================================================================================== 
        lbl_Author=Label( Frame1_Cont,text="Author",bd=5,font=("goudy old style",15),bg="silver")
        lbl_Author.place(x=10,y=215,height=40,width=150)
        txt_Author=Entry( Frame1_Cont,textvariable=self.var_Author,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Author.place(x=170,y=215,height=40,width=150)
    #====Departments============================================================================================================================================================================== 
        lbl_Departments=Label( Frame1_Cont,text="Departments",font=("goudy old style",15),bg="silver")
        lbl_Departments.place(x=340,y=15,height=40,width=150)
        txt_Departments=ttk.Combobox(Frame1_Cont,state='readonly',textvariable=self.var_Department,justify=CENTER,font=("goudy old style",15),values=("SELECT","IT","HM","BEED","BSED","BSOA"))
        txt_Departments.place(x=500,y=15,height=40,width=150)     
        txt_Departments.current(0)
    #====date_purchase======================================================================================================================================================================== 
        lbl_date_purchase=Label( Frame1_Cont,text="Date of Purchase",font=("goudy old style",15),bg="silver")
        lbl_date_purchase.place(x=340,y=65,height=40,width=152)
        self.txt_date_purchase=Entry( Frame1_Cont,textvariable=self.var_date_purchase,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        self.txt_date_purchase.place(x=500,y=65,height=40,width=150)
        self.txt_date_purchase.insert(0,'choose Date')
        self.txt_date_purchase.bind("<1>",self.calendar2)
    #====Cost==============================================================================================================================================================================      
        lbl_Cost=Label( Frame1_Cont,text=" Cost",font=("goudy old style",15),bg="silver")
        lbl_Cost.place(x=340,y=115,height=40,width=150)
        txt_Cost=Entry( Frame1_Cont,textvariable=self.var_Cost,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Cost.place(x=500,y=115,height=40,width=150)        
    #====Address============================================================================================================================================================================== 
        lbl__Address=Label(Frame1_Cont,text="Address",font=("goudy old style",15),bg="silver")
        lbl__Address.place(x=340,y=165,height=40,width=150)
        self.txt_Address=Text(Frame1_Cont,font=("goudy old style",15),bd=5,bg="lightyellow")
        self.txt_Address.place(x=500,y=165,height=70,width=150)             
    #====Id==============================================================================================================================================================================       
        lbl_ID=Label( Frame2_Cont2,text="Id",font=("goudy old style",12),bg="silver")
        lbl_ID.place(x=10,y=30,height=40,width=110)
        txt_ID=Entry( Frame2_Cont2,textvariable=self.var_Ide,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_ID.place(x=125,y=30,height=40,width=120)
    #====Name=======================================================================================================================================================================       
        lbl_name=Label( Frame2_Cont2,text="Name",font=("goudy old style",12),bg="Silver")
        lbl_name.place(x=10,y=75,width=110,height=40)
        txt_name=Entry( Frame2_Cont2,textvariable=self.var_Name,justify=CENTER,font=("goudy old style",15),bg="lightyellow",bd=5)
        txt_name.place(x=125,y=75,height=40,width=120)       
    #====Course==============================================================================================================================================================================   
        lbl_course=Label( Frame2_Cont2,text="Course",font=("goudy old style",12),bg="silver")
        lbl_course.place(x=10,y=120,height=40,width=110)
        txt_course=ttk.Combobox( Frame2_Cont2,state="readonly",textvariable=self.var_Course,justify=CENTER,font=("goudy old style",15),values=("SELECT","IT","HM","BEED","BSED","BSOA"))
        txt_course.place(x=125,y=120,height=40,width=120)
        txt_course.current(0)
    #====Gender======================================================================================================================================================================== 
        lbl_gender=Label( Frame2_Cont2,text="Gender",font=("goudy old style",12),bg="silver")
        lbl_gender.place(x=10,y=165,height=40,width=110)
        txt_gender=ttk.Combobox( Frame2_Cont2,state="readonly",textvariable=self.var_Gender,justify=CENTER,font=("goudy old style",15),values=("SELECT",'MALE','FEMALE'))
        txt_gender.place(x=125,y=165,height=40,width=120)
        txt_gender.current(0)
    #====book============================================================================================================================================================================== 
        lbl_Item=Label( Frame2_Cont2,text="Book",bd=5,font=("goudy old style",12),bg="silver")
        lbl_Item.place(x=255,y=30,height=40,width=110)
        txt_Item=Entry( Frame2_Cont2,textvariable=self.var_Book,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Item.place(x=370,y=30,height=40,width=120)
    #I====tem============================================================================================================================================================================== 
        lbl_Item=Label( Frame2_Cont2,text="Quantity",bd=5,font=("goudy old style",12),bg="silver")
        lbl_Item.place(x=255,y=75,height=40,width=110)
        txt_Item=Entry( Frame2_Cont2,textvariable=self.var_Item,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        txt_Item.place(x=370,y=75,height=40,width=120)
    #====Contact NUmber=====================================================================================================================================================================      
        lbl_contact_number=Label( Frame2_Cont2,text="Contact Number",bd=5,font=("goudy old style",12),bg="silver")
        lbl_contact_number.place(x=255,y=120,height=40,width=110)
        txt_contact_number=Entry( Frame2_Cont2,textvariable=self.var_Contact_number,justify=CENTER,font=("goudy old style",12),bd=5,bg="lightyellow")
        txt_contact_number.place(x=370,y=120,height=40,width=120)
    #====Date===============================================================================================================================================================================================
        lbl_Date=Label( Frame2_Cont2,text="Date",bd=5,font=("goudy old style",12),bg="silver")
        lbl_Date.place(x=255,y=165,height=40,width=110)
        self.txt_Date=Entry( Frame2_Cont2,textvariable=self.var_Date,justify=CENTER,font=("goudy old style",15),bd=5,bg="lightyellow")
        self.txt_Date.place(x=370,y=165,height=40,width=120)
        self.txt_Date.insert(0,'choose Date')
        self.txt_Date.bind("<1>",self.calendar3)     
    #====BUTTON1 Inventory=========================================================================================================================================================================================        
        btn_add=Button(Frame3_btn,text="Add",command=self.add_library,justify=CENTER,font=("goudy old style",15),bd=5,bg="#2196f3",fg="black",cursor="hand2").place(x=0,y=0,height=50,width=175)
        btn_Update=Button(Frame3_btn,text="Update",command=self.lib,font=("goudy old style",15),bd=5,bg="#4caf50",fg="black",cursor="hand2").place(x=175,y=0,height=50,width=175)
        btn_Delete=Button(Frame3_btn,text="Delete",command=lambda:self.deleteLib(),font=("goudy old style",15),bd=5,bg="#f44336",fg="black",cursor="hand2").place(x=350,y=0,height=50,width=175)
        btn_Clear=Button(Frame3_btn,text="Clear",command=self.clear_libra,font=("goudy old style",15),bd=5,bg="#607d8b",fg="black",cursor="hand2").place(x=525,y=0,height=50,width=175)
    #====BUTTON2 Borrower========================================================================================================================================================================================= 
        btn_save=Button(Frame3_btn2,text="Save",command=self.add_Book,justify=CENTER,font=("goudy old style",15),bd=5,bg="#2196f3",fg="black",cursor="hand2").place(x=0,y=0,height=50,width=145)
        btn_Update=Button(Frame3_btn2,text="Update",command=self.updateBR,font=("goudy old style",15),bd=5,bg="#4caf50",fg="black",cursor="hand2").place(x=145,y=0,height=50,width=145)
        btn_Delete=Button(Frame3_btn2,text="Delete",command=self.deleterc,font=("goudy old style",15),bd=5,bg="#f44336",fg="black",cursor="hand2").place(x=290,y=0,height=50,width=140)
        btn_Clear=Button(Frame3_btn2,text="Clear",command=self.clear_data_book,font=("goudy old style",15),bd=5,bg="#607d8b",fg="black",cursor="hand2").place(x=430,y=0,height=50,width=140)
    #========================================================================================================================================================================================================================================================================================
    #====Frame Inventory Library==================================================================================================================================================================== 
        frame=Frame(self.Menu2,bd=3,relief=RIDGE)
        frame.place(x=0,y=500,width=775,height=350)

        frame1=Frame(self.Menu2,bd=3,relief=RIDGE)
        frame1.place(x=903,y=500,width=775,height=350)
    #====Scroll bar=====================================================================================================================================================================      
        scrolly=Scrollbar(frame,orient=VERTICAL)
        scrollx=Scrollbar(frame,orient=HORIZONTAL)
        self.libraryCR=ttk.Treeview(frame,columns=("booknumber","Title of Book","Genre","Quantity","Author","Department","Date of Purchase","Cost","Address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.libraryCR.yview)
        scrollx.config(command=self.libraryCR.xview)

    #====Table=====================================================================================================================================================================    
        self.libraryCR.heading("booknumber",text="Book number")
        self.libraryCR.heading("Title of Book",text="Title of Book")
        self.libraryCR.heading("Genre",text="Genre")
        self.libraryCR.heading("Quantity",text="Quantity")
        self.libraryCR.heading("Author",text="Author")
        self.libraryCR.heading("Department",text="Department")
        self.libraryCR.heading("Date of Purchase",text="Date of Purchase")
        self.libraryCR.heading("Cost",text="Cost")
        self.libraryCR.heading("Address",text="Address")
        self.libraryCR["show"]="headings"
    #====Column=================================================================================================================================================================== 
  
        self.libraryCR.column("booknumber",width=150)
        self.libraryCR.column("Title of Book",width=150)
        self.libraryCR.column("Genre",width=150)
        self.libraryCR.column("Quantity",width=150)
        self.libraryCR.column("Author",width=150)
        self.libraryCR.column("Department",width=150)
        self.libraryCR.column("Date of Purchase",width=150)
        self.libraryCR.column("Cost",width=150)
        self.libraryCR.column("Address",width=150)     
        self.libraryCR.pack(fill=BOTH,expand=True)
        self.libraryCR.bind("<ButtonRelease-1>",self.get_data_lib)
        self.show_library()
#=================================================================================================================================================================================================================================       
    #=================================================================================================================================================================================================================================       
        scrolly=Scrollbar(frame1,orient=VERTICAL)
        scrollx=Scrollbar(frame1,orient=HORIZONTAL)
        self.row_user=ttk.Treeview(frame1,columns=("Id","name","course","gender","book","quantity","contact_number","date"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.row_user.yview)
        scrollx.config(command=self.row_user.xview)

        self.row_user.heading("Id",text="Id")
        self.row_user.heading("name",text="name")
        self.row_user.heading("course",text="Course")
        self.row_user.heading("gender",text="gender")
        self.row_user.heading("book",text="Book")
        self.row_user.heading("quantity",text="quantity")
        self.row_user.heading("contact_number",text="contact_number")
        self.row_user.heading("date",text="Date")
        self.row_user["show"]="headings"

        self.row_user.column("Id",width=150)
        self.row_user.column("name",width=150)
        self.row_user.column("course",width=150)
        self.row_user.column("gender",width=150)
        self.row_user.column("book",width=150)
        self.row_user.column("quantity",width=150)
        self.row_user.column("contact_number",width=150)
        self.row_user.column("date",width=150)
        self.row_user.pack(fill=BOTH, expand=True)
        self.row_user.bind("<ButtonRelease-1>",self.get_data_book)
        self.show_book()
#================================================================================================================================================================= ================================================================       
    #===========FUNCTION AND DECLARATION====================================================================================================================================================== ================================================================       
               
    def add_library(self):  
        try:
            if self.var_booknumber.get()=="":
              messagebox.showerror('error','All field most required',parent=self.root)
            else:
                cnx=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                cur=cnx.cursor(prepared=True) 
                cur.execute("SELECT * FROM `library` WHERE booknumber=%s",(self.var_booknumber.get(),))
                row=cur.fetchone()
                if row!=None:
                 row=messagebox.showerror("ERROR","Sorry Try Again\n This number Already Asign")
                else:
                        cur.execute('insert into library VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)',(
                                                                        self.var_booknumber.get(),
                                                                        self.var_Tob.get(),
                                                                        self.var_Tyob.get(),
                                                                        self.var_Quantity.get(),
                                                                        self.var_Author.get(),
                                                                        self.var_Department.get(),
                                                                        self.var_date_purchase.get(),
                                                                        self.var_Cost.get(),
                                                                        self.txt_Address.get('1.0',END)
                                                                                                                   
                                                                   )) 
                        cnx.commit()  
                        messagebox.showinfo('success','Data inserted',parent=self.root) 
                        self.show_library()     
                              
        except Exception as ex:
         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
 
    def show_library(self):
        try:
            con = mysql.connector.connect(user="root", host="localhost", password="Kipes182002", database="capstone")
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM library")
                rows = cur.fetchall()
                self.libraryCR.delete(*self.libraryCR.get_children())
                for row in rows:
                 self.libraryCR.insert('', 'end', values=rows)
            except Exception as ex:
             messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
         if con.is_connected():
            con.close()
            
    def lib(self):
    
        if self.var_booknumber.get()=="":
         messagebox.showerror("Error", "Please select First Record to update", parent=self.root)
        else:
            try:
                row=messagebox.askokcancel("Confirm","Do you Realy Want to Update?",parent=self.root)      
             
                conlib=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                sor=conlib.cursor()  
                sor.execute("Update library set  title_of_book=%s,type_of_book=%s,quantity=%s,author=%s,department=%s,date_of_purchase=%s,cost=%s,address=%s where booknumber=%s",(                                                                               
                                        self.var_Tob.get(),
                                        self.var_Tyob.get(),                                         
                                        self.var_Quantity.get(),                                                                       
                                        self.var_Author.get(),
                                        self.var_Department.get(),
                                        self.var_date_purchase.get(),
                                        self.var_Cost.get(),
                                        self.txt_Address.get('1.0',END),
                                        self.var_booknumber.get()
                                                          ))
                conlib.commit()
               
                self.show_library()
                self.clear_libra()                      
            except Exception as ex:
             messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
            finally:
             if conlib.is_connected():
                conlib.close()
                    
    def get_data_lib(self,ev):
         f=self.libraryCR.focus()
         libraryCR=(self.libraryCR.item(f))
         rows=(libraryCR['values'])
         self.var_booknumber.set(rows[0]),
         self.var_Tob.set(rows[1]),
         self.var_Tyob.set(rows[2]),
         self.var_Quantity.set(rows[3]),
         self.var_Author.set(rows[4]),
         self.var_Department.set(rows[5]),
         self.var_date_purchase.set(rows[6]),
         self.var_Cost.set(rows[7]),
         self.txt_Address.insert(END,rows[8])
         
    def clear_libra(self):
         self.var_booknumber.set(""),
         self.var_Tob.set(""),
         self.var_Tyob.set(""),
         self.var_Quantity.set(""),
         self.var_Author.set(""),
         self.var_Department.set("SELECT"),
         self.var_date_purchase.set(""),
         self.var_Cost.set(""),
         self.txt_Address.delete("1.0",END),   
                
    def add_Book(self):
            try:
                    if self.var_Ide.get()=="":
                            messagebox.showerror("Try Again","All Field Required",parent=self.root)
                    else:
                            book=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                            receipt=book.cursor(prepared=True)
                            receipt.execute("Select * from `book` where Id=%s",(self.var_Ide.get(),))
                            row_book=receipt.fetchone()
                            if row_book !=None:
                                    messagebox.showerror("Error","Try Again\nThis ID already Asign")
                            else:
                                    receipt.execute('insert into book VALUES (%s, %s, %s, %s, %s, %s, %s, %s)',(
                                                        self.var_Ide.get(),
                                                        self.var_Name.get(),
                                                        self.var_Course.get(),
                                                        self.var_Gender.get(),
                                                        self.var_Book.get(),
                                                        self.var_Item.get(),
                                                        self.var_Contact_number.get(),
                                                        self.var_Date.get(),                       
                                    ))
                                    book.commit()
                                    messagebox.showinfo("Success","Data save successfully")
                                    self.show_book()
                                    self.clear_libra() 
            except Exception as ex:
                messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)     
                              
    def show_book(self):
            try:
                    showbook= mysql.connector.connect(user="root", host="localhost", password="Kipes182002", database="capstone")
                    showrec= showbook.cursor()
                    try:
                            showrec.execute('SELECT * from book',)   
                            rows_book=showrec.fetchall()  
                            self.row_user.delete(*self.row_user.get_children())
                            for row in rows_book:
                                    self.row_user.insert('', 'end', values=row)
                    except Exception as ex:
                        messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
            finally:
                if showbook.is_connected():
                 showbook.close()
                 
    def get_data_book(self, event: tk.Event):
         f=self.row_user.focus()
         row_user=(self.row_user.item(f))
         data=(row_user['values'])
         self.var_Ide.set(data[0]),
         self.var_Name.set(data[1]),
         self.var_Course.set(data[2]),
         self.var_Gender.set(data[3]),
         self.var_Book.set(data[4]),
         self.var_Item.set(data[5]),
         self.var_Contact_number.set(data[6]),
         self.var_Date.set(data[7])
         "",                         
    def clear_data_book(self):
         self.var_Ide.set(""),
         self.var_Name.set(""),
         self.var_Course.set("SELECT"),
         self.var_Gender.set("SELECT"),
         self.var_Book.set(""),
         self.var_Item.set(""),
         self.var_Contact_number.set(""),
         self.var_Date.set("")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
    def updateBR(self):
        if self.var_Ide.get()=="":
         messagebox.showerror("Error", "Please select First Record to update", parent=self.root)
        else:
            try:
                row=messagebox.askyesno("Confirm","Do you Realy Want to Update?",parent=self.root)      
                
                con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                sor=con.cursor()  
                sor.execute("Update book set  name=%s,course=%s,gender=%s,book=%s,quantity=%s,contact_number=%s,date=%s where Id=%s ",(
                                                 
                                     self.var_Name.get(),
                                     self.var_Course.get(),
                                     self.var_Gender.get(),
                                     self.var_Book.get(),
                                     self.var_Item.get(),
                                     self.var_Contact_number.get(),
                                     self.var_Date.get(),
                                     self.var_Ide.get(),     
                                                          ))
                con.commit()  
                
                self.show_book()
                
                self.clear_data_book()
            except Exception as ex:
             messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
           
    def deleteLib(self):
        if self.var_booknumber.get()=="":
         messagebox.showwarning('Error!','Please select data you want to Delete',parent=self.root)
        else:
                try:    
                    row=messagebox.askyesno('Delete',"Do you really want to delete this data?",parent=self.root)
                    if row>0: 
                            con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                            cur=con.cursor() 
                            query="delete from library where booknumber=%s"
                            value=(self.var_booknumber.get(),)
                            cur.execute(query,value)
                            con.commit()  
                            messagebox.showinfo("delete","Data delete Successfully")
                            con.commit()
                            self.show_library()
                            self.clear_libra()                       
                except Exception as ex:
                         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
                         
    def deleterc(self):
        if self.var_Ide.get()=="":
         messagebox.showwarning('Error!','Please select data you want to Delete',parent=self.root)
        else:
                try:    
                    row=messagebox.askyesno('Delete',"Do you really want to delete this data?",parent=self.root)
                    if row>0: 
                            con=mysql.connector.connect(user="root",host="localhost",password="Kipes182002",database="capstone")
                            cur=con.cursor() 
                            query="delete from book where Id=%s"
                            value=(self.var_Ide.get(),)
                            cur.execute(query,value)
                            con.commit()  
                            messagebox.showinfo("delete","Data delete Successfully")
                            con.commit()
                            self.show_book()                       
                except Exception as ex:
                         messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
                         
#================================================================================================================================================================= ================================================================                    
    #====ITEM LIST========================================================================================================================================================================================================================================================================================
    def Item(self):
        self.Menu3=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="#191825",fg="black")
        self.Menu3.place(x=0,y=100,relwidth=1,height=845)
        
        Frame1_Cont1=LabelFrame(self.Menu3,relief=RIDGE,border=3,bg="#80B3FF")
        Frame1_Cont1.place(x=0,y=0,relwidth=1,height=835)


    #====Title==================================================================================================================================================================== 

        title3=Label(Frame1_Cont1,font=("goudy old style",15),bd=4,bg="#0f4d7d",fg="white")
        title3.place(x=0,y=0,relwidth=1,height=60)
  
        btn1=Button(title3,text="Inventory",command=lambda:self.Imvent_1(),font=("goudy old style",15),relief=FLAT,activebackground="white",bg="#0f4d7d",fg="white")
        btn1.place(x=5,y=0,height=50,width=110)  
        
        btn2=Button(title3,text="Library",command=lambda:self.Library1(),font=("goudy old style",15),relief=FLAT,activebackground="white",bg="#0f4d7d",fg="white")
        btn2.place(x=120,y=0,height=50,width=110)
        
        btn3=Button(title3,text="Book Reciept",command=lambda:self.boook_rc(),font=("goudy old style",15),relief=FLAT,activebackground="white",bg="#0f4d7d",fg="white")
        btn3.place(x=235,y=0,height=50,width=110)
        
        btn4=Button(title3,text="Item Reciept",command=lambda:self.borrow_it(),font=("goudy old style",15),relief=FLAT,activebackground="white",bg="#0f4d7d",fg="white")
        btn4.place(x=380,y=0,height=50,width=110)
    #====IVENTORY===================================================================================================================================================================  
    def Imvent_1(self):
        Frame1_Cont1=LabelFrame(self.Menu3,relief=RIDGE,border=1,bg="silver")
        Frame1_Cont1.place(x=0,y=60,relwidth=1,height=655)  
    
    #====Frame Inventory==================================================================================================================================================================== 
        self.frame=Frame(Frame1_Cont1,bd=3,relief=RIDGE)
        self.frame.place(x=0,y=120,relwidth=1,height=540) 
        
        item=Button(Frame1_Cont1,text="print",command=lambda:self.item_it())
        item.place(x=50,y=0)
        
        title3=Label(Frame1_Cont1,text="INVENTORY",font=("goudy old style",15),bd=4,bg="#0f4d7d",fg="white")
        title3.place(x=0,y=60,relwidth=1,height=60)
    #====INVENTORY=====================================================================================================================================================================      
        scrolly=Scrollbar(self.frame,orient=VERTICAL)
        scrollx=Scrollbar(self.frame,orient=HORIZONTAL)
        self.Inventory=ttk.Treeview(self.frame,columns=("Item number","Department","Product_Name","Quantity","Category","Item_Description","Date_of_Purchase","Cost","Address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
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
        self.Inventory.column("Address",width=150)
        self.Inventory.pack(fill=BOTH,expand=True)
        #self.Inventory.bind("<ButtonRelease-1>",self.get_data_invent)
        self.show_Int()  
    #====LIBRARY IVENTORY=================================================================================================================================================================== 
    def Library1(self):
        Frame1_Cont3=LabelFrame(self.Menu3,relief=RIDGE,border=1,bg="silver")
        Frame1_Cont3.place(x=0,y=60,relwidth=1,height=655) 
        
        #====Frame Book==================================================================================================================================================================== 
        frame_book=Frame(Frame1_Cont3,bd=3,relief=RIDGE)
        frame_book.place(x=0,y=120,relwidth=1,height=540) 
         
        title6=Label(Frame1_Cont3,text="NSC \n\t\tINVENTORY LIBRARY\t\t\t",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title6.place(x=0,y=60,relwidth=1,height=60) 
      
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
    #====book Receipt=================================================================================================================================================================== 
    def boook_rc(self):
        Frame1_Cont5=LabelFrame(self.Menu3,relief=RIDGE,border=1,bg="silver")
        Frame1_Cont5.place(x=0,y=60,relwidth=1,height=655)  
           
        #====Frame Book Receipt==================================================================================================================================================================== 
        frame_RC=Frame(Frame1_Cont5,bd=3,relief=RIDGE)
        frame_RC.place(x=0,y=120,relwidth=1,height=540)
        
        title5=Label(Frame1_Cont5,text="Book Receipt",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title5.place(x=0,y=60,relwidth=1,height=60)
        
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
        self.Inventory.pack(fill=BOTH,eexpand=True)
        self.show_bkrc()
    #====BORROWER=================================================================================================================================================================== 
    def borrow_it(self):
        Frame1_Cont4=LabelFrame(self.Menu3,relief=RIDGE,border=1,bg="silver")
        Frame1_Cont4.place(x=0,y=60,relwidth=1,height=655)  
        
        #====Frame Borrower==================================================================================================================================================================== 
        frame_brw=Frame(Frame1_Cont4,bd=3,relief=RIDGE)
        frame_brw.place(x=0,y=120,relwidth=1,height=540)
        
        title4 = Label(Frame1_Cont4,text="Item Receipt", font =("goudy old style", 20), bg= "#0f4d7d",bd=10, fg="White")
        title4.place(x=0,y=60,relwidth=1,height=60)  
        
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
        self.Inventory.bind("<ButtonRelease-1>",self.get_data_borrow)
        self.show2()
    
    def item_it(txt):
        print_item=tempfile.mkdtemp('.txt')
        os.startfile(print_item,'print')    
#===================================================================================================================================================================    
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
#================================================================================================================================================================= ================================================================        
    #====Item Rc=================================================================================================================================================================== 
         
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
#================================================================================================================================================================= ================================================================          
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
#================================================================================================================================================================= ================================================================         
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
#================================================================================================================================================================= ================================================================                   
    #==QR CODE==========================================================================================================================================================================
    def Qr_code(self):
        self.Menu4=LabelFrame(self.IMg,relief=RIDGE,border=3,bg="#191825",fg="black")
        self.Menu4.place(x=0,y=100,relwidth=1,height=845)
        
    #====Content===================================================================================================================================================================
       
        self.var_Item_number=StringVar()
        self.var_Department=StringVar()
        self.var_P_Name=StringVar()
        self.var_itemU=StringVar()
        self.var_Category=StringVar()
        self.var_Cost=StringVar()
        self.var_Price=StringVar()  
        self.var_Item_Description=StringVar()
        self.var_date_of_purchase =StringVar()
        self.var_Address=StringVar()
   
        self.var_booknumber=StringVar()
        self.var_Tob=StringVar()
        self.var_Tyob=StringVar()
        self.var_Quantity=StringVar()
        self.var_Author=StringVar()
        self.var_depart_qr=StringVar()
        self.var_date_purchase=StringVar()
        self.var_cost=StringVar()
        self.var_address=StringVar()
            
        self.var_qrcode=StringVar() 
#================================================================================================================================================================= ================================================================                  
    #====LABEL AND FRAME=====================================================================================================================================================================
        
        Frame1_Cont=LabelFrame(self.Menu4,relief=RIDGE,border=3,bg="steel blue")
        Frame1_Cont.place(x=0,y=0,relwidth=1,height=840)

        Frame1_Cont2=LabelFrame(Frame1_Cont,relief=RIDGE,border=5,bg="#80B3FF")
        Frame1_Cont2.place(x=0,y=5,width=505,height=690)

        Frame1_Cont3=LabelFrame(Frame1_Cont,relief=RIDGE,border=5,bg="#80B3FF")
        Frame1_Cont3.place(x=510,y=5,width=500,height=690)

        Frame2_Cont2=LabelFrame(Frame1_Cont,relief=RIDGE,border=5,bg="#80B3FF")
        Frame2_Cont2.place(x=1015,y=5,width=265,height=690)
        
        Frame1_pan=LabelFrame(Frame1_Cont2,relief=RIDGE,border=1,bg="#80B3FF")
        Frame1_pan.place(x=5,y=85,width=485,height=360)
        
        Frame1_pan2=LabelFrame(Frame1_Cont3,relief=RIDGE,border=1,bg="#80B3FF")
        Frame1_pan2.place(x=5,y=85,width=485,height=360)
        
        Frame3_btn=LabelFrame(Frame1_pan,relief=RIDGE,border=1,bg="#80B3FF")
        Frame3_btn.place(x=0,y=298,relwidth=1,height=60)

        Frame3_btn2=LabelFrame(Frame1_pan2,relief=RIDGE,border=1,bg="#80B3FF")
        Frame3_btn2.place(x=0,y=298,relwidth=1,height=60)
        
        lbl=LabelFrame(Frame1_Cont3,relief=RIDGE,border=5,bg="#80B3FF")
        lbl.place(x=0,y=0,relwidth=1,height=80)
        
        lbl2=LabelFrame(Frame1_Cont2,relief=RIDGE,border=5,bg="#80B3FF")
        lbl2.place(x=0,y=0,relwidth=1,height=80)
        
        lbl3=LabelFrame(Frame2_Cont2,relief=RIDGE,border=5,bg="#80B3FF")
        lbl3.place(x=0,y=0,relwidth=1,height=80)
#================================================================================================================================================================= ================================================================        
    #==QR CODE FRAME AND LABEL============================================================================================================================================================================== 
        QRcode=Frame(Frame2_Cont2,relief=RIDGE,border=5,bg="Steel Blue")
        QRcode.place(x=0,y=85,relwidth=1,height=230)
        
        self.var_qrcode=Text(QRcode,bd=4,bg="white",font=("goudy old style", 12),width=225,height=220)
        self.var_qrcode.grid(row=0,column=0) 
        self.var_qrcode.pack(fill=X)          
       
        gen_QRcode=Frame(Frame2_Cont2,relief=RIDGE,border=2,bg="Steel Blue")
        gen_QRcode.place(x=0,y=380,relwidth=1,height=225)
        
        self.qrc0de=Label(gen_QRcode,text='No Qrcode\nAvailable',font=('Goudy Old style',15),bg='#3f51b5',fg='white',bd=2,relief=RIDGE)
        self.qrc0de.place(x=45,y=20,width=180,height=180)
        
        title6=Label(lbl,text="INVENTORY\nLIBRARY",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title6.place(x=0,y=0,relwidth=1,height=70)
        
        title2=Label(lbl2,text="INVENTORY",font=("goudy old style",15),bg="#0f4d7d",fg="white")
        title2.place(x=0,y=0,relwidth=1,height=70)
     
        title3= Label(lbl3, text="Data Review", font=("goudy old style", 15), bg="#0f4d7d", fg="white")
        title3.place(x=0,y=0,relwidth=1,height=70)
    #===Button============================================================================================================================================================================== 
        btn_code=LabelFrame(Frame2_Cont2,relief=RIDGE,border=2,bg="#3f51b5")
        btn_code.place(x=0,y=610,relwidth=1,height=60)
        btn_clear=Button(btn_code,text="Clear",justify=CENTER,command=lambda:self.cleared_qr(),font=("goudy old style",15),bd=5,bg="#f44235",fg="black",cursor="hand2").place(x=0,y=2,height=52,relwidth=1)
    #===Item Number============================================================================================================================================================================== 
        lbl_ID = Label(Frame1_pan, text="Item Number", font=("goudy old style", 10), bg="silver")
        lbl_ID.place(x=10,y=10,height=40,width=110)
        txt_ID = Entry(Frame1_pan,state="readonly",textvariable=self.var_Item_number, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_ID.place(x=125,y=10,height=40,width=110)
    #===Department=======================================================================================================================================================================       
        lbl_Department = Label(Frame1_pan, text=" Department", font=("goudy old style", 10), bg="Silver")
        lbl_Department.place(x=10,y=55,width=110,height=40)
        txt_Department =Entry(Frame1_pan,state="readonly",textvariable=self.var_Department, justify=CENTER,font=("goudy old style", 10),bd=5,bg="lightyellow")
        txt_Department.place(x=125,y=55,height=40,width=110)           
    #===Product_Name ==============================================================================================================================================================================   
        lbl_Product_Name = Label(Frame1_pan, text="Product_Name", font=("goudy old style", 10), bg="silver")
        lbl_Product_Name.place(x=10,y=100,height=40,width=110)
        txt_Product_Name =Entry(Frame1_pan,state="readonly",textvariable=self.var_P_Name, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Product_Name.place(x=125,y=100,height=40,width=110)
    #===Quantity============================================================================================================================================================================= 
        lbl_Quantity = Label(Frame1_pan, text="Quantity", font=("goudy old style", 10), bg="silver")
        lbl_Quantity.place(x=10,y=145,height=40,width=110)
        txt_Quantity = Entry(Frame1_pan,state="readonly",textvariable=self.var_itemU, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Quantity.place(x=125,y=145,height=40,width=110)
    #===Category============================================================================================================================================================================== 
        lbl_Category = Label(Frame1_pan, text="Category", bd=5, font=("goudy old style", 10), bg="silver")
        lbl_Category.place(x=10,y=190,height=40,width=110)
        txt_Category = Entry(Frame1_pan,state="readonly",textvariable=self.var_Category, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Category.place(x=125,y=190,height=40,width=110)
    #===Item_Description============================================================================================================================================================================== 
        lbl_Item_Description = Label(Frame1_pan, text="Item_Description", font=("goudy old style", 10), bg="silver")
        lbl_Item_Description.place(x=250,y=10,height=40,width=110)
        txt_Item_Description = Entry(Frame1_pan,state="readonly",textvariable=self.var_Item_Description, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Item_Description.place(x=365,y=10,height=40,width=110)     
    #===Date_of_Purchase======================================================================================================================================================================== 
        lbl_Date_of_Purchase = Label(Frame1_pan, text="Date_of_Purchase", font=("goudy old style", 10), bg="silver")
        lbl_Date_of_Purchase.place(x=250,y=55,height=40,width=110)
        txt_Date_of_Purchase = Entry(Frame1_pan,state="readonly",textvariable=self.var_date_of_purchase, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Date_of_Purchase.place(x=365,y=55,height=40,width=110)
    #===Cost==============================================================================================================================================================================      
        lbl_Cost = Label(Frame1_pan, text=" Cost", font=("goudy old style", 10), bg="silver")
        lbl_Cost.place(x=250,y=100,height=40,width=110)
        txt_Cost = Entry(Frame1_pan,state="readonly",textvariable=self.var_Cost, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Cost.place(x=365,y=100,height=40,width=110)
    #===Price==============================================================================================================================================================================      
        lbl_Price = Label(Frame1_pan, text="Price", font=("goudy old style", 10), bg="silver")
        lbl_Price.place(x=250,y=145,height=40,width=110)
        txt_Price = Entry(Frame1_pan,state="readonly",textvariable=self.var_Price, justify=CENTER, font=("goudy old style", 10), bd=5, bg="lightyellow")
        txt_Price.place(x=365,y=145,height=40,width=110)        
    #===Address============================================================================================================================================================================== 
        lbl__Addr = Label(Frame1_pan, text="Address", font=("goudy old style", 10), bg="silver")
        lbl__Addr.place(x=250,y=190,height=40,width=110)
        txt_Address=Entry(Frame1_pan,textvariable=self.var_Address,state="readonly",font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Address.place(x=365,y=190,height=40,width=110)
    #===BUTTON1 Inventory=========================================================================================================================================================================================        
        btn_Recheck=Button(Frame3_btn,text="Recheck data",command=self.recheck_data,justify=CENTER,font=("goudy old style",12),bd=5,bg="#2196f3",fg="black",cursor="hand2").place(x=5,y=0,height=55,width=155)
        btn_Generate=Button(Frame3_btn,text="Generate",command=self.Qrcode,font=("goudy old style",15),bd=5,bg="#4caf50",fg="black",cursor="hand2").place(x=162,y=0,height=55,width=155)
        #btn_Delete=Button(Frame3_btn,text="Delete",command=self,font=("goudy old style",15),bd=5,bg="#f44336",fg="black",cursor="hand2").place(x=344,y=0,height=55,width=100)
        btn_Clear=Button(Frame3_btn,text="Clear",command=self.clearqr,font=("goudy old style",15),bd=5,bg="#607d8b",fg="black",cursor="hand2").place(x=318,y=0,height=55,width=155)
    #===BUTTON2 Borrower========================================================================================================================================================================================= 
        btn_Recheck=Button( Frame3_btn2,text="Recheck data",command=self.recheck_Lib,justify=CENTER,font=("goudy old style",12),bd=5,bg="#2196f3",fg="black",cursor="hand2").place(x=5,y=0,height=55,width=155)
        btn_Generate=Button(  Frame3_btn2,text="Generate",command=self.Qrcode_Lib,font=("goudy old style",15),bd=5,bg="#4caf50",fg="black",cursor="hand2").place(x=162,y=0,height=55,width=155)
        #btn_Delete=Button( Frame3_btn2,text="Delete",command=self,font=("goudy old style",15),bd=5,bg="#f44336",fg="black",cursor="hand2").place(x=344,y=0,height=55,width=100)
        btn_Clear=Button( Frame3_btn2,text="Clear",command=self.clear_libqr,font=("goudy old style",15),bd=5,bg="#607d8b",fg="black",cursor="hand2").place(x=318,y=0,height=55,width=155)
    #===Book Number==============================================================================================================================================================================       
        lbl_Book=Label( Frame1_pan2,text="Book Number",font=("goudy old style",10),bg="silver")
        lbl_Book.place(x=10,y=20,height=40,width=110)
        txt_ID=Entry( Frame1_pan2,state="readonly",textvariable=self.var_booknumber,justify=CENTER,font=("goudy old style",10),bd=5,bg="lightyellow").place(x=125,y=20,height=40,width=110)
    #===Title of Book=======================================================================================================================================================================       
        lbl_Title=Label( Frame1_pan2,text=" Title of Book",font=("goudy old style",10),bg="Silver")
        lbl_Title.place(x=10,y=65,width=110,height=40)
        txt_Title=Entry( Frame1_pan2,state="readonly",textvariable=self.var_Tob,justify=CENTER,font=("goudy old style",10),bg="lightyellow",bd=5)
        txt_Title.place(x=125,y=65,height=40,width=110)       
    #===Type of Book ==============================================================================================================================================================================   
        lbl_Type=Label( Frame1_pan2,text="Type of Book",font=("goudy old style",10),bg="silver")
        lbl_Type.place(x=10,y=110,height=40,width=110)
        txt_Type=Entry( Frame1_pan2,state="readonly",textvariable=self.var_Tyob,justify=CENTER,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Type.place(x=125,y=110,height=40,width=110)
    #===Quantity============================================================================================================================================================================= 
        lbl_Quantity=Label( Frame1_pan2,text="Quantity",font=("goudy old style",10),bg="silver")
        lbl_Quantity.place(x=10,y=155,height=40,width=110)
        txt_Quantity=Entry( Frame1_pan2,state="readonly",textvariable=self.var_Quantity,justify=CENTER,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Quantity.place(x=125,y=155,height=40,width=110)
    #===Author============================================================================================================================================================================== 
        lbl_Author=Label( Frame1_pan2,text="Author",bd=5,font=("goudy old style",10),bg="silver")
        lbl_Author.place(x=10,y=200,height=40,width=110)
        txt_Author=Entry( Frame1_pan2,state="readonly",textvariable=self.var_Author,justify=CENTER,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Author.place(x=125,y=200,height=40,width=110)
    #===Departments============================================================================================================================================================================== 
        lbl_Departments=Label( Frame1_pan2,text="Departments",font=("goudy old style",10),bg="silver")
        lbl_Departments.place(x=250,y=20,height=40,width=110)
        txt_Departments=Entry( Frame1_pan2,textvariable=self.var_depart_qr,state="readonly",justify=CENTER,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Departments.place(x=365,y=20,height=40,width=110)     
    #===Date_of_Purchase======================================================================================================================================================================== 
        lbl_Date_of_Purchase=Label( Frame1_pan2,text="Date_of_Purchase",font=("goudy old style",10),bg="silver")
        lbl_Date_of_Purchase.place(x=250,y=65,height=40,width=110)
        txt_Date_of_Purchase=Entry( Frame1_pan2,state="readonly",textvariable=self.var_date_purchase,justify=CENTER,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Date_of_Purchase.place(x=365,y=65,height=40,width=110)       
    #===Cost==============================================================================================================================================================================      
        lbl_Cost=Label( Frame1_pan2,text=" Cost",font=("goudy old style",10),bg="silver")
        lbl_Cost.place(x=250,y=110,height=40,width=110)
        txt_Cost=Entry( Frame1_pan2,state="readonly",textvariable=self.var_cost,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_Cost.place(x=365,y=110,height=40,width=110)        
    #===Address============================================================================================================================================================================== 
        lbl__Address=Label(Frame1_pan2,text="Address",font=("goudy old style",10),bg="silver")
        lbl__Address.place(x=250,y=155,height=40,width=110)
        txt_address=Entry(Frame1_pan2,state="readonly",textvariable=self.var_address,font=("goudy old style",10),bd=5,bg="lightyellow")
        txt_address.place(x=365,y=155,height=40,width=110)
#================================================================================================================================================================= ================================================================       
    #===Frame Inventory Library==================================================================================================================================================================== 
        frameLib=Frame(Frame1_Cont3,bd=3,relief=RIDGE)
        frameLib.place(relwidth=1,height=230,x=0,y=450)
    #===Frame Inventory==================================================================================================================================================================== 
        frame=Frame(Frame1_Cont2,bd=1,relief=RIDGE)
        frame.place(relwidth=1,height=230,x=0,y=450)
    #===data_rowORY=====================================================================================================================================================================      
        scrolly=Scrollbar(frame,orient=VERTICAL)
        scrollx=Scrollbar(frame,orient=HORIZONTAL)
        self.data_row=ttk.Treeview(frame,columns=("Item_number","departments","product_name","quantity","category","item_description","date_of_purchase","cost","price","address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.data_row.yview)
        scrollx.config(command=self.data_row.xview)
    #===Heading=================================================================================================================================================================== 
        self.data_row.heading("Item_number",text="Item number")
        self.data_row.heading("departments",text="departments")
        self.data_row.heading("product_name",text="Product_Name")
        self.data_row.heading("quantity",text="Quantity")
        self.data_row.heading("category",text="Category")
        self.data_row.heading("item_description",text="Item_description")
        self.data_row.heading("date_of_purchase",text="Date_of_purchase")
        self.data_row.heading("cost",text="Cost")
        self.data_row.heading("price",text="Price")
        self.data_row.heading("address",text="Address")
        self.data_row["show"]="headings"
    #===Column=================================================================================================================================================================== 
        self.data_row.column("Item_number",width=150)
        self.data_row.column("departments",width=150)
        self.data_row.column("product_name",width=150)
        self.data_row.column("quantity",width=150)
        self.data_row.column("category",width=150)
        self.data_row.column("item_description",width=150)
        self.data_row.column("date_of_purchase",width=150)
        self.data_row.column("cost",width=150)
        self.data_row.column("price",width=150)
        self.data_row.column("address",width=150)
        self.data_row.pack(fill=BOTH,eexpand=True)
        self.data_row.bind("<ButtonRelease-1>",self.get_data_inventqr)
        self.show_qr()
    #===Scroll bar=====================================================================================================================================================================      
        scrolly=Scrollbar(frameLib,orient=VERTICAL)
        scrollx=Scrollbar(frameLib,orient=HORIZONTAL)
        self.libraryCR=ttk.Treeview(frameLib,columns=("booknumber","Title of Book","Type of Book","Quantity","Author","Department","Date of Purchase","Cost","Address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.libraryCR.yview)
        scrollx.config(command=self.libraryCR.xview)
    #===Table=====================================================================================================================================================================    
        self.libraryCR.heading("booknumber",text="Book number")
        self.libraryCR.heading("Title of Book",text="Title of Book")
        self.libraryCR.heading("Type of Book",text="Type of Book")
        self.libraryCR.heading("Quantity",text="Quantity")
        self.libraryCR.heading("Author",text="Author")
        self.libraryCR.heading("Department",text="Department")
        self.libraryCR.heading("Date of Purchase",text="Date of Purchase")
        self.libraryCR.heading("Cost",text="Cost")
        self.libraryCR.heading("Address",text="Address")
        self.libraryCR["show"]="headings"
    #Column=================================================================================================================================================================== 
        self.libraryCR.column("booknumber",width=150)
        self.libraryCR.column("Title of Book",width=150)
        self.libraryCR.column("Type of Book",width=150)
        self.libraryCR.column("Quantity",width=150)
        self.libraryCR.column("Author",width=150)
        self.libraryCR.column("Department",width=150)
        self.libraryCR.column("Date of Purchase",width=150)
        self.libraryCR.column("Cost",width=150)
        self.libraryCR.column("Address",width=150)     
        self.libraryCR.pack(fill=BOTH,expand=True)
        self.libraryCR.bind("<ButtonRelease-1>", lambda event: self.get_data_libqr(event))
        self.show_library_qr()
#==============FUNCTION AND DECLARATION=================================================================================================================================================== ================================================================              
    #==INVENTORY========================================================================================================================================================================= 
    def show_library_qr(self):
        try:
            con = mysql.connector.connect(user="root", host="localhost", password="Kipes182002", database="capstone")
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM library")
                rows = cur.fetchall()
                self.libraryCR.delete(*self.libraryCR.get_children())
                for row in rows:
                 self.libraryCR.insert('', 'end', values=rows)
            except Exception as ex:
             messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
         if con.is_connected():
            con.close()
         
    def get_data_libqr(self, event=None):
         f=self.libraryCR.focus()
         libraryCR=(self.libraryCR.item(f))
         rows=(libraryCR['values'])
         self.var_booknumber.set(rows[0]),
         self.var_Tob.set(rows[1]),
         self.var_Tyob.set(rows[2]),
         self.var_Quantity.set(rows[3]),
         self.var_Author.set(rows[4]),
         self.var_depart_qr.set(rows[5]),
         self.var_date_purchase.set(rows[6]),
         self.var_cost.set(rows[7]),
         self.var_address.set(rows[8])      
    #===LIBRARY===================================================================================================================================================================           
    def show_qr(self):
        try:
            con = mysql.connector.connect(user="root", host="localhost", password="Kipes182002", database="capstone")
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM invent")
                rows = cur.fetchall()
                self.data_row.delete(*self.data_row.get_children())
                for row in rows:
                 self.data_row.insert('', 'end', values=rows)
            except Exception as ex:
             messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
         if con.is_connected():
            con.close()
            
    def get_data_inventqr(self, event: tk.Event | None = None):
        f=self.data_row.focus()
        data_row=(self.data_row.item(f))
        rows=data_row['values']
        self.var_Item_number.set(rows[0]),
        self.var_Department.set(rows[1]),
        self.var_P_Name.set(rows[2]),
        self.var_itemU.set(rows[3]),
        self.var_Category.set(rows[4]),
        self.var_Item_Description.set(rows[5]),
        self.var_date_of_purchase.set(rows[6]),
        self.var_Cost.set(rows[7]),
        self.var_Price.set(rows[8]),
        self.var_Address.set(rows[9])
        
    def clearqr(self):
                self.var_Item_number.set(""), 
                self.var_Department.set(""),
                self.var_P_Name.set(""),
                self.var_itemU.set(""),
                self.var_Category.set(""),
                self.var_Cost.set(""),
                self.var_Price.set(""),
                self.var_Item_Description.set(""),
                self.var_date_of_purchase.set("")
                self.var_Address.set("")
                self.var_qrcode.delete("1.0",END)
               
    def clear_libqr(self):
         self.var_booknumber.set(""),
         self.var_Tob.set(""),
         self.var_Tyob.set(""),
         self.var_Quantity.set(""),
         self.var_Author.set(""),
         self.var_depart_qr.set(""),
         self.var_date_purchase.set(""),
         self.var_cost.set(""),
         self.var_address.set("")   
         self.var_qrcode.delete("1.0",END)
 #=================================================================================================================================================================================================================================       
    #=================================================================================================================================================================================================================================            
    def recheck_data(self):
              self.var_qrcode.insert(END,"Item Number:\t\t"+ self.var_Item_number.get()+"\n")
              self.var_qrcode.insert(END,"Department:\t\t"+ self.var_Department.get()+"\n")
              self.var_qrcode.insert(END,"Product Name:\t\t"+ self.var_P_Name.get()+"\n")
              self.var_qrcode.insert(END,"Quantity:\t\t"+ self.var_itemU.get()+"\n")
              self.var_qrcode.insert(END,"Category:\t\t"+ self.var_Category.get()+"\n")
              self.var_qrcode.insert(END,"Cost:\t\t"+ self.var_Cost.get()+"\n")
              self.var_qrcode.insert(END,"Price:\t\t"+ self.var_Price.get()+"\n")
              self.var_qrcode.insert(END,"Item Description:\t\t"+self.var_Item_Description.get()+"\n")
              self.var_qrcode.insert(END,"date of purchase:\t\t"+ self.var_date_of_purchase.get()+"\n")
              self.var_qrcode.insert(END,"Address:\t\t"+ self.var_Address.get()+"\n")
       
#=================================================================================================================================================================================================================================       
    #=================================================================================================================================================================================================================================             
    def recheck_Lib(self):
             self.var_qrcode.insert(END,"Book Number:\t\n"+ self.var_booknumber.get()+"\n\n")
             self.var_qrcode.insert(END,"Title of book:\t\n"+ self.var_Tob.get()+"\n\n")
             self.var_qrcode.insert(END,"Genre:\t\n"+ self.var_Tyob.get()+"\n\n")
             self.var_qrcode.insert(END,"Quantity:\t\n"+ self.var_Quantity.get()+"\n\n")
             self.var_qrcode.insert(END,"Author:\t\n"+ self.var_Author.get()+"\n\n")
             self.var_qrcode.insert(END,"Department:\t\n"+ self.var_depart_qr.get()+"\n\n")
             self.var_qrcode.insert(END,"Date of Purchase:\t\n"+self.var_date_purchase.get()+"\n\n")
             self.var_qrcode.insert(END,"Cost:\t\n"+ self.var_cost.get()+"\n\n")
             self.var_qrcode.insert(END,"Address:\t\n"+ self.var_address.get()+"\n\n")
#=================================================================================================================================================================================================================================                     
    #===QRCODE=================================================================================================================================================================== 
    def Qrcode(self):

        if self.var_Item_number.get()=="":
           self.var_Department.get()=="",
           self.var_P_Name.get()=="",
           self.var_itemU.get()=="",
           self.var_Category.get()=="",
           self.var_Cost.get()=="",
           self.var_Price.get()=="",
           self.var_Item_Description.get()=="",
           self.var_date_of_purchase.get()=="",
           self.var_Address.get()==""
           messagebox.showerror('Error👎👎👎','Select record to genearte Qr code',parent=self.root)
        else:
                if self.var_Item_number.get()==None:
                 messagebox.askokcancel('❓❓❓','Do you wantt to Generate QRcode')
                else:
                 messagebox.showinfo("Success👍👍👍","Qr code Generate\nSuccessfully")
                qr_data=(f"Item Number:\t{ self.var_Item_number.get()}\nDepartment:\t\t{self.var_Department.get()}\nProduct Name:\t{self.var_P_Name.get()}\nQuantity:\t\t{self.var_itemU.get()}\nCategory:\t\t{self.var_Category.get()}\nCost:\t\t\t{self.var_Cost.get()}\nPrice:\t\t\t{self.var_Price.get()}\nItem Description:\t{self.var_Item_Description.get()}\nDate of Purchase:{self.var_date_of_purchase.get() }\nAddress:\t\t{self.var_Address.get()}")
                qr_coder=qrcode.make(qr_data)
          
                print(qr_coder)
                qr_coder=resizeimage.resize_cover(qr_coder,[180,180])
                qr_coder.save("Qr Code/Qrcode_"+str(self.var_Item_number.get()+str(self.var_Department.get())+'.png'))
                self.qr_im=ImageTk.PhotoImage(file="Qr Code/Qrcode_"+str(self.var_Item_number.get()+str(self.var_Department.get())+'.png'),)
                self.qrc0de.config(image=self.qr_im)
                               
    #===QRCODE===================================================================================================================================================================      
    def Qrcode_Lib(self):
        if self.var_booknumber.get()=="":
         self.var_Tob.get()==""
         self.var_Tyob.get()==""
         self.var_Quantity.get()==""
         self.var_Author.get()==""
         self.var_depart_qr.get()==""
         self.var_date_purchase.get()==""
         self.var_cost.get()==""
         self.var_address.get()==""
         messagebox.showerror('Error👎👎👎','Select record to genearte Qr code',parent=self.root)
        else:
                if self.var_booknumber.get()==" ":
                 messagebox.askokcancel('❓❓❓','Do you wantt to Generate QRcode')
                else:
                 messagebox.showinfo("Success👍👍👍","Qr code Generate\nSuccessfully")
                qr_data_lib=(f"Book Number:\t\n{ self.var_booknumber.get()}\n\t\nTitle of book:\t\n{self.var_Tob.get()}\n\t\nGenre:\t\n{self.var_Tyob.get()}\n\t\nQuantity:\t\n{self.var_Quantity.get()}\n\t\nAuthor:\t\n{self.var_Author.get()}\n\t\nDepartments:\t\n{self.var_depart_qr.get()}\n\t\nDate of purchase:\t\n{self.var_date_purchase.get()}\n\t\nCost:\t\n{self.var_cost.get()}\n\t\nAddress:\t\n{self.var_address.get()}")
                qr_coder_lib=qrcode.make( qr_data_lib)

                print(qr_coder_lib)
                qr_coder_lib=resizeimage.resize_cover(qr_coder_lib,[180,180])
                qr_coder_lib.save("Qr_code_lib/Qrcode_"+str(self.var_booknumber.get()+str(self.var_depart_qr.get())+'.png'))
                self.qr_im=ImageTk.PhotoImage(file="Qr_code_lib/Qrcode_"+str(self.var_booknumber.get()+str(self.var_depart_qr.get())+'.png'),)
                self.qrc0de.config(image=self.qr_im)
 #=========HOME PAGE========================================================================================================================================================================================================================       
    #======LABEL AND FRAME===========================================================================================================================================================================================================================              
              
    def homepage21(self): 
        cont3=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="steel blue")
        cont3.place(x=0,y=0,relwidth=1,height=100)
           
        title1= Label(cont3,text="Northern Samar Colleges \n Catarman N. Samar \n nsceduc@gmail.com nscportal.com ", font=("goudy old style", 15), bg="#0f4d7d", fg="white")
        title1.place(x=0,y=0,relwidth=1,height=90)   
        
        cont=LabelFrame(self.IMg,relief=RIDGE,border=1,bg="steel blue")
        cont.place(x=0,y=100,width=1120,height=845)
        
        tandd=LabelFrame(self.IMg,relief=RIDGE,border=1,bg="steel blue")
        tandd.place(x=1120,y=100,width=560,height=845)
         
        self.nsc=Image.open("images/nscis.png")
        self.nsc=self.nsc.resize((1117,842))
        self.nsc=ImageTk.PhotoImage(self.nsc)
        lbl_nsc=Label(cont,image=self.nsc,bg="black")
        lbl_nsc.place(x=0,y=0,height=842,width=1117)
        
        
        footer=LabelFrame(self.IMg,bg="#80B3FF",bd=5,relief=RIDGE)
        footer.place(x=0,y=945,relwidth=1,height=100)
        lbl_footer= Label (footer,justify=CENTER,text="\t\t\t\t\t\t\t\t Inventory Management System \n \t\t\t\t\t\t\t\t Northern Samar Colleges\n \t\t\t\t\t\t\t\t Develope by KJJ'S",font =("times new roman", 15,"bold"), bg= "#4d636d", bd=5,fg="white",anchor="w",padx=1)
        lbl_footer.place(y=0,x=0,relwidth=1,height=90)
     
        self.label=Label(tandd,font=("goudy old style",20),bg= "gray", bd=5,)
        self.label.place(x=0,y=0, height=100, width=555)
        self.my_time_page()

    def about(self):
        self.Menu5=LabelFrame(self.IMg,relief=RIDGE,border=5,bg="#191825",fg="black")
        self.Menu5.place(x=0,y=100,relwidth=1,height=845)
        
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
        
        lbl.place(x=0,y=0,width=1100,height=835) 
        about_us=Label(lbl,text="About",font=('Baskerville Old Face',80),fg="black",bg='#98E4FF')
        about_us.place(x=300,y=30,width=500,height=80)
        
        what=Label(lbl,text="What is Inventory Management System?",font=('Baskerville Old Face',25),fg="black",bg='#98E4FF')
        what.place(x=300,y=200,width=550,height=30)
        
        wahtis=Label(lbl,text="We conduct this study because:",font=('Baskerville Old Face',25),fg="black",bg='#98E4FF')
        wahtis.place(x=280,y=450,width=550,height=30)  
           
        Frame1_An=Frame(self.Menu5,relief='ridge',border=0,bg="#0f4d7d")
        Frame1_An.place(x=1100,y=0,width=570,height=835)
        
        self.im1=Image.open("images/Invent.jpg")
        self.im1=ImageTk.PhotoImage(self.im1)
        
        self.im2=Image.open("images/Inventory.jpg")
        self.im2=ImageTk.PhotoImage(self.im2)
        
        self.im3=Image.open("images/ng.png")
        self.im3=ImageTk.PhotoImage(self.im3)
        
        self.lbl_change_img=Label(Frame1_An,bg="white")
        self.lbl_change_img.place(x=0,y=0,height=835,width=570)     
        self.animate()
        
    def animate(self):
        self.im=self.im1
        self.im1=self.im2
        self.im2=self.im3
        self.im3=self.im
        self.lbl_change_img.config(image=self.im)
        self.lbl_change_img.after(3000,self.animate)       
                       
    def cleared_qr(self):
        self.qr_coder_lib=('No Qrcode\nAvailable')
        self.qr_im=('No Qrcode\nAvailable')
        self.qr_ime=('No Qrcode\nAvailable')
#==========FUNCTION AND DECLARARION=======================================================================================================================================================================================================================       
    #==============LOGIN AND SIGNUP===================================================================================================================================================================================================================              
        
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
        self.var_lgn_admin.get()=="admin",
        self.var_pass_admin.get()=="pass"    
          
        
        lbl_login_admin=Label(Lgn32,text="Username:",font=("goudy old style",15),bg="steel blue")
        lbl_login_admin.place(x=10,y=210,height=40,width=130)  
        txt_login_admin=Entry(Lgn32,textvariable=self.var_lgn_admin,justify=CENTER,font=("goudy old style",15),bd=1,bg="steel blue")
        txt_login_admin.place(x=130,y=210,height=40,width=150)

        lbl_Password_admin=Label(Lgn32,text="Password:",font=("goudy old style",15),bg="steel blue")
        lbl_Password_admin.place(x=10,y=260,width=130,height=40)
        txt_Password_admin=tk.Entry(Lgn32,textvariable=self.var_pass_admin,show="*",justify=CENTER,font=("goudy old style",15),bg="steel blue",bd=1)
        txt_Password_admin.place(x=130,y=260,height=40,width=150)
       
        btn_login=Button(Lgn32,command=self.login,text="Login",font=("goudy old style",15,"bold"),bg="green",cursor="hand2",bd=5,relief=RIDGE,state='normal')
        btn_login.place(x=10,y=330,height=40,width=140)

        btn_Clr=Button(Lgn32,command=self.Clear_1,text="Clear",font=("goudy old style",15,"bold"),bg="red",cursor="hand2",bd=5,relief=RIDGE,state='normal')
        btn_Clr.place(x=155,y=330,height=40,width=140)
        
    def Clear_1(self):
           self.var_lgn_admin.set(""),
           self.var_pass_admin.set("")  
        
    def my_time_page12(self):
        time_string=strftime('Time:''%H:%M:%S %p \t  Date:%x  \t Day: %A')
        self.label12.config(text=time_string)
        self.label12.after(1000,self.my_time_page12)  
 
    def Clearusse(self):
           self.var_lgnuser.set(""),
           self.var_passuser.set("")
         
 #====FUNCTION AND DECLARATION=============================================================================================================================================================================================================================       
    #=================================================================================================================================================================================================================================              
    def my_time_page3(self):
        time_string=strftime('Time:''%H:%M:%S %p \n  Date:%x  \n Day: %A')
        self.labelet.config(text=time_string)
        self.labelet.after(1000,self.my_time_page3)      
    def homepage3(self): 
        self.IMger=LabelFrame(self.root,relief=RIDGE,border=5,bg="silver")
        self.IMger.place(x=230,y=0,width=1135,height=840)
    def clear3(self):
        self.var_Id.set(""),
        self.var_Name.set(""),
        self.var_User.set(""),
        self.var_Pass.set(""),
        self.var_Age.set(""),
        self.var_Bdt.set(""),
        self.var_Occ.set(""),
        self.var_Gender.set("")         
    def exiter(self):
        if messagebox.askyesno("Confirm","Do you Realy Want to Exit?",parent=self.root):
                self.root.destroy()
  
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
       
        self.txt_Date_of_Purchase.delete(0,END)
        self.txt_Date_of_Purchase.insert(0,cal.get_date())
        
    def calendar1(self,event):
        global cal1, root1
        root1=Toplevel()
        root1.grab_set()    
        root1.title('Choose Date')  
        root1.geometry('250x220+590+370') 
        root1.resizable(False,False)
          
        cal1=Calendar(root1,selectmode='day',date_pattern='mm/dd/yy')
        cal1.place(x=0,y=0) 
        
        self.submit1=Button(root1,text='Submit',bg="silver",bd=5,cursor="hand2",activebackground='green',command=lambda:self.grab_date1())
        self.submit1.place(x=80,y=190)
        
    def grab_date1(self): 
        self.txt_date.delete(0,END)
        self.txt_date.insert(0,cal1.get_date())
        
    def calendar2(self,event):
        global cal2, date
        date=Toplevel()
        date.grab_set()    
        date.title('Choose Date')  
        date.geometry('250x220+590+370') 
        date.resizable(False,False)
          
        cal2=Calendar(date,selectmode='day',date_pattern='mm/dd/yy')
        cal2.place(x=0,y=0) 
        
        self.submit1=Button(date,text='Submit',bg="silver",bd=5,cursor="hand2",activebackground='green',command=lambda:self.grab_date2())
        self.submit1.place(x=80,y=190)
        
    def grab_date2(self): 
        self.txt_date_purchase.delete(0,END)
        self.txt_date_purchase.insert(0,cal2.get_date())
        
    def calendar3(self,event):
        global cal3, purchase
        purchase=Toplevel()
        purchase.grab_set()    
        purchase.title('Choose Date')  
        purchase.geometry('250x220+590+370') 
        purchase.resizable(False,False)
          
        cal3=Calendar(purchase,selectmode='day',date_pattern='mm/dd/yy')
        cal3.place(x=0,y=0) 
        
        self.submit3=Button(purchase,text='Submit',bg="silver",bd=5,cursor="hand2",activebackground='green',command=lambda:self.grab_date3())
        self.submit3.place(x=80,y=190)
        
    def grab_date3(self): 
        self.txt_Date.delete(0,END)
        self.txt_Date.insert(0,cal3.get_date())
           
if __name__=="__main__":
    root = Tk()
    app = Nscis(root)
    root.mainloop()