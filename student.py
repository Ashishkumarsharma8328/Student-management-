import tkinter as tk
from tkinter import ttk, messagebox
import pymysql


class Std:
    def clr(self,r,g,b):
        return f'#{r:02x}{g:02x}{b:02x}'

    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry("1536x1536+0+0")

        tk.Label(self.root, text="Student Management System",
                 bd=4, relief="raised", bg="light green",
                 font=("elephant",40,"bold")
                 ).pack(side="top", fill="x")

        optframe = tk.Frame(self.root, bd=4, relief="raised",
                            bg=self.clr(230,150,200))
        optframe.place(x=50, y=100,
                       width=self.width/3,
                       height=self.height-180)

        tk.Button(optframe, text="Add_Student",
                  command=self.addFrameFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=0,column=0,pady=30)

        tk.Button(optframe, text="Search_Student",
                  command=self.searchFrameFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=1,column=0,pady=30)

        tk.Button(optframe, text="Update_Record",
                  command=self.updateFrameFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=2,column=0,pady=30)

        tk.Button(optframe, text="Show_All",
                  command=self.showAllFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=3,column=0,pady=30)

        tk.Button(optframe, text="Remove_Student",
                  command=self.removeFrameFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=4,column=0,pady=30)

        self.detframe = tk.Frame(self.root, bd=5, relief="raised",
                                 bg=self.clr(150,230,120))
        self.detframe.place(x=self.width/3+100, y=100,
                            width=self.width/2+50,
                            height=self.height-180)

        tk.Label(self.detframe, text="Record Details",
                 font=("arial",30,"bold"),
                 bg=self.clr(150,230,120)
                 ).pack(side="top", fill="x")

        self.tabFun()

    # ---------------- TABLE ----------------
    def tabFun(self):
        frame = tk.Frame(self.detframe, bd=4, relief="sunken", bg="cyan")
        frame.place(x=20, y=80,
                    width=self.width//2,
                    height=self.height-280)

        x = tk.Scrollbar(frame, orient="horizontal")
        y = tk.Scrollbar(frame, orient="vertical")
        x.pack(side="bottom", fill="x")
        y.pack(side="right", fill="y")

        self.table = ttk.Treeview(
            frame,
            columns=("roll","name","fname","sub","grade"),
            xscrollcommand=x.set,
            yscrollcommand=y.set
        )
        x.config(command=self.table.xview)
        y.config(command=self.table.yview)

        self.table.heading("roll", text="Roll_No")
        self.table.heading("name", text="Name")
        self.table.heading("fname", text="Father_Name")
        self.table.heading("sub", text="Subject")
        self.table.heading("grade", text="Grade")

        self.table["show"] = "headings"
        self.table.pack(fill="both", expand=1)

    # ---------------- DATABASE ----------------
    def dbFun(self):
        self.con = pymysql.connect(
            host="localhost",
            user="root",
            password="Fax@#456",
            database="rec"
        )
        self.cur = self.con.cursor()

    # ---------------- ADD ----------------
    def addFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge",
                                 bg=self.clr(150,180,250))
        self.addFrame.place(width=self.width/3,
                            height=self.height-180,
                            x=self.width/3+80, y=100)

        labels = ["Roll_No","Name","Father_Name","Subject","Grade"]
        self.ent = []

        for i,l in enumerate(labels):
            tk.Label(self.addFrame, text=l,
                     font=("arial",20,"bold"),
                     bg=self.clr(150,180,250)
                     ).grid(row=i,column=0,pady=20)

            e = tk.Entry(self.addFrame,
                         font=("arial",20,"bold"), bd=3)
            e.grid(row=i,column=1,pady=20)
            self.ent.append(e)

        self.rollNo, self.name, self.fname, self.sub, self.grade = self.ent

        tk.Button(self.addFrame, text="Enter",
                  command=self.addFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=5,columnspan=2,pady=30)

    def addFun(self):
        try:
            self.dbFun()
            self.cur.execute(
                "INSERT INTO student VALUES(%s,%s,%s,%s,%s)",
                (int(self.rollNo.get()), self.name.get(),
                 self.fname.get(), self.sub.get(),
                 self.grade.get())
            )
            self.con.commit()
            self.con.close()
            messagebox.showinfo("Success","Student Added Successfully")
            self.addFrame.destroy()
            self.showAllFun()
        except Exception as e:
            messagebox.showerror("Error",str(e))

    # ---------------- SEARCH ----------------
    def searchFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge",
                                 bg=self.clr(150,180,250))
        self.addFrame.place(width=self.width/3, height=250,
                            x=self.width/3+80, y=100)

        tk.Label(self.addFrame, text="Roll_No",
                 font=("arial",20,"bold"),
                 bg=self.clr(150,180,250)
                 ).grid(row=0,column=0,pady=30)

        self.rollNo = tk.Entry(self.addFrame,
                               font=("arial",20,"bold"))
        self.rollNo.grid(row=0,column=1,pady=30)

        tk.Button(self.addFrame, text="Search",
                  command=self.searchFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=1,columnspan=2)

    def searchFun(self):
        self.dbFun()
        self.cur.execute(
            "SELECT * FROM student WHERE roll_no=%s",
            (int(self.rollNo.get()),)
        )
        row = self.cur.fetchone()
        self.table.delete(*self.table.get_children())
        if row:
            self.table.insert("", tk.END, values=row)
            self.addFrame.destroy()
        else:
            messagebox.showinfo("Info","Record Not Found")
        self.con.close()

    # ---------------- SHOW ALL ----------------
    def showAllFun(self):
        self.dbFun()
        self.cur.execute("SELECT * FROM student")
        rows = self.cur.fetchall()
        self.table.delete(*self.table.get_children())
        for r in rows:
            self.table.insert("", tk.END, values=r)
        self.con.close()

    # ---------------- UPDATE ----------------
    def updateFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge",
                                 bg=self.clr(150,180,250))
        self.addFrame.place(width=self.width/3,
                            height=self.height-180,
                            x=self.width/3+80, y=100)

        labels = ["Roll_No","Name","Father_Name","Subject","Grade"]
        self.ent = []

        for i,l in enumerate(labels):
            tk.Label(self.addFrame, text=l,
                     font=("arial",20,"bold"),
                     bg=self.clr(150,180,250)
                     ).grid(row=i,column=0,pady=20)

            e = tk.Entry(self.addFrame,
                         font=("arial",20,"bold"), bd=3)
            e.grid(row=i,column=1,pady=20)
            self.ent.append(e)

        self.rollNo, self.name, self.fname, self.sub, self.grade = self.ent

        tk.Button(self.addFrame, text="Update",
                  command=self.updateFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=5,columnspan=2,pady=30)

    def updateFun(self):
        try:
            self.dbFun()
            self.cur.execute(
                """UPDATE student 
                   SET name=%s, father_name=%s,
                       subject=%s, grade=%s
                   WHERE roll_no=%s""",
                (self.name.get(), self.fname.get(),
                 self.sub.get(), self.grade.get(),
                 int(self.rollNo.get()))
            )
            self.con.commit()
            self.con.close()
            messagebox.showinfo("Success","Record Updated Successfully")
            self.addFrame.destroy()
            self.showAllFun()
        except Exception as e:
            messagebox.showerror("Error",str(e))

    # ---------------- REMOVE ----------------
    def removeFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge",
                                 bg=self.clr(150,180,250))
        self.addFrame.place(width=self.width/3, height=250,
                            x=self.width/3+80, y=100)

        tk.Label(self.addFrame, text="Roll_No",
                 font=("arial",20,"bold"),
                 bg=self.clr(150,180,250)
                 ).grid(row=0,column=0,pady=30)

        self.rollNo = tk.Entry(self.addFrame,
                               font=("arial",20,"bold"))
        self.rollNo.grid(row=0,column=1,pady=30)

        tk.Button(self.addFrame, text="Delete",
                  command=self.removeFun,
                  font=("arial",20,"bold"),
                  width=20).grid(row=1,columnspan=2)

    def removeFun(self):
        if messagebox.askyesno("Confirm","Are you sure to delete this record?"):
            try:
                self.dbFun()
                self.cur.execute(
                    "DELETE FROM student WHERE roll_no=%s",
                    (int(self.rollNo.get()),)
                )
                self.con.commit()
                self.con.close()
                messagebox.showinfo("Success","Record Deleted Successfully")
                self.addFrame.destroy()
                self.showAllFun()
            except Exception as e:
                messagebox.showerror("Error",str(e))


root = tk.Tk()
obj = Std(root)
root.mainloop()
