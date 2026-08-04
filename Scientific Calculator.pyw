import tkinter
from tkinter import messagebox
from tkinter import *
from tkinter import ttk
from tkinter import Frame
import math


frm = Tk()
frm.geometry('463x535+0+0')
frm.title("Calculator")
frm.resizable(False,False)
frm.config(bg = 'lightblue')


bb = 'powder blue'
ff = 'black'
hh = 2
ww = 6


calc = Frame(frm,bg='lightblue',relief=RIDGE)
calc.grid()


main_entry = Entry(calc, font='arial 20 bold', width=28, bd=20, justify=RIGHT, foreground='black', background = 'powderblue')
main_entry.grid(row=0 , column = 0 , columnspan = 4 , pady=1 )
main_entry.insert(0,"0")

main_label = Label(calc,text="Scientific Calculator", bd=11,font="tahoma 28 bold",justify=CENTER)
main_label.grid(row=0,column=4,columnspan=4,pady=5)






class CALC():
    def __init__(self):
        self.total = 0
        self.current = ""
        self.input_value = True
        self.check_sum = False
        self.ope = ""
        self.result = False

    def numberenter(self, num):
        self.result = False
        firstnum = main_entry.get()
        secondnum = str(num)
        if self.input_value:
            self.current = secondnum
            self.input_value = False
        else:
            if secondnum == '.':
                if secondnum in firstnum:
                    return
            self.current = firstnum + secondnum
            self.display(self.current)


    def sum_of_total(self):
        self.result = True
        self.current = float(self.current)
        if self.check_sum == True:
            self.valid_function()
        else:
            self.total = float(main_entry.get())


    def display(self,value):
        main_entry.delete(0,END)
        main_entry.insert(0,value)

    def valid_function(self):
        if self.ope == "add":
            self.total += self.current

        if self.ope == "sub":
            self.total -= self.current

        if self.ope == "mul":
            self.total *= self.current

        if self.ope == "div":
            self.total /= self.current

        if self.ope == "mod":
            self.total %= self.current

        self.input_value = True
        self.check_sum = False
        self.display(self.total)


    def operation(self,ope):
        self.current = float(self.current)
        if self.check_sum:
            self.valid_function()
        elif not self.result:
            self.total = self.current
            self.input_value = True
        self.check_sum = True
        self.ope = ope
        self.result = False

    def pi(self):
        self.result = False
        self.current = math.pi
        self.display(self.current)

    def ee(self):
        self.result = False
        self.current = math.e
        self.display(self.current)


    def log(self):
        self.result = False
        self.current = math.log(float(main_entry.get()))
        self.display(self.current)


    def exp(self):
        self.result = False
        self.current = math.exp(float(main_entry.get()))
        self.display(self.current)



    def log2(self):
        self.result = False
        self.current = math.log2(float(main_entry.get()))
        self.display(self.current)


    def log10(self):
        self.result = False
        self.current = math.log10(float(main_entry.get()))
        self.display(self.current)



    def asinh(self):
        self.result = False
        self.current = math.asinh(float(main_entry.get()))
        self.display(self.current)



    def acosh(self):
        self.result = False
        self.current = math.acosh(float(main_entry.get()))
        self.display(self.current)


    def cosh(self):
        self.result = False
        self.current = math.cosh(math.radians(float(main_entry.get())))
        self.display(self.current)


    def cos(self):
        self.result = False
        self.current = math.cos(math.radians(float(main_entry.get())))
        self.display(self.current)


    def tan(self):
        self.result = False
        self.current = math.tan(math.radians(float(main_entry.get())))
        self.display(self.current)


    def tanh(self):
        self.result = False
        self.current = math.tanh(math.radians(float(main_entry.get())))
        self.display(self.current)


    def sin(self):
        self.result = False
        self.current = math.sin(math.radians(float(main_entry.get())))
        self.display(self.current)


    def sinh(self):
        self.result = False
        self.current = math.sinh(math.radians(float(main_entry.get())))
        self.display(self.current)

    def sqrt(self):
        self.result = False
        self.current = math.sqrt(float(main_entry.get()))
        self.display(self.current)


    def pos_neg(self):
        self.result = False
        self.current = -(float(main_entry.get()))
        self.display(self.current)


    def clear(self):
        self.result = False
        self.current = "0"
        self.display(0)
        self.input_value = True


    def all_clear(self):
        self.clear()
        self.total = 0


added_value = CALC()

numberpad = "789456123"
i=0
btn=[]

for j in range(2,5):
    for k in range(3):
        btn.append(Button(calc,font=('Times New Roman',20,'bold'),fg='black',pady=1,width=ww,height=hh,bd=3,text=numberpad[i]))
        btn[i].grid(row=j , column=k , pady=1)
        btn[i] ["command"] = lambda x = numberpad[i]:added_value.numberenter(x)
        i+=1

btn_clear = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text=chr(67), command = added_value.clear)
btn_clear.grid(row=1,column=0 ,pady=1)

btn_allclear = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text=chr(67)+chr(69), command = added_value.all_clear)
btn_allclear.grid(row=1,column=1 ,pady=1)

btn_sqrt = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="√", command = added_value.sqrt)
btn_sqrt.grid(row=1,column=2 ,pady=1)

btn_add = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="+" ,command= lambda:added_value.operation("add"))
btn_add.grid(row=1,column=3 ,pady=1)

btn_sub = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="-" ,command= lambda:added_value.operation("sub"))
btn_sub.grid(row=2,column=3 ,pady=1)

btn_mul = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="x" ,command= lambda:added_value.operation("mul"))
btn_mul.grid(row=3,column=3 ,pady=1)

btn_div = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text=chr(247) ,command= lambda:added_value.operation("div"))
btn_div.grid(row=4,column=3 ,pady=1)

btn0 = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="0",command= lambda:added_value.numberenter(0))
btn0.grid(row=5,column=0 ,pady=1)

btn_dot = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text=".",command= lambda:added_value.numberenter("."))
btn_dot.grid(row=5,column=1 ,pady=1)

btn_pn = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text=chr(177), command = added_value.pos_neg)
btn_pn.grid(row=5,column=2 ,pady=1)

btn_equal = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="=" , command = added_value.sum_of_total)
btn_equal.grid(row=5, column=3 ,pady=1)

btn_pi = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="π",command= lambda:added_value.pi())
btn_pi.grid(row=5,column=4 ,pady=1)

btn_cos = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="Cos", command = added_value.cos)
btn_cos.grid(row=1,column=5 ,pady=1)

btn_tan = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="Tan", command = added_value.tan)
btn_tan.grid(row=1,column=6 ,pady=1)

btn_sin = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="Sin", command = added_value.sin)
btn_sin.grid(row=1,column=4 ,pady=1)

btn_cosh = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="Cosh", command = added_value.cosh)
btn_cosh.grid(row=2,column=5 ,pady=1)

btn_tanh = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="Tanh", command = added_value.tanh)
btn_tanh.grid(row=2,column=6 ,pady=1)

btn_sinh = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="Sinh", command = added_value.sinh)
btn_sinh.grid(row=2,column=4 ,pady=1)

btn_log = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="log", command = added_value.log)
btn_log.grid(row=3,column=4 ,pady=1)

btn_log2 = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="log2", command = added_value.log2)
btn_log2.grid(row=3,column=5 ,pady=1)

btn_log10 = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="log10", command = added_value.log10)
btn_log10.grid(row=3,column=6 ,pady=1)

btn_exp = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="exp", command = added_value.exp)
btn_exp.grid(row=5,column=6 ,pady=1)

btn_mod = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="mod" ,command= lambda:added_value.operation("mod"))
btn_mod.grid(row=4, column=4 ,pady=1)

btn_E = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="e", command = lambda:added_value.ee())
btn_E.grid(row=5, column=5 ,pady=1)

btn_ri = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text=")",command= lambda:added_value.numberenter(")"))
btn_ri.grid(row=4, column=6 ,pady=1)

btn_le = Button(calc, pady=1,bd=3,fg='black',font=('Times New Roman',20,'bold'),width=ww,height=hh,text="(",command= lambda:added_value.numberenter("("))
btn_le.grid(row=4, column=5 ,pady=1)

#=====================================================================================================================


def iexit():
    iexit = tkinter.messagebox.askyesno('Scientific Calculator System','Confirm if you want to exit')
    if iexit >0:
        frm.destroy()
        return

def scientific():
    frm.resizable(False,False)
    frm.geometry("850x540+0+0")

def standard():
    frm.resizable(False,False)
    frm.geometry('463x535+0+0')


menubar = Menu(frm)



filemenu = Menu(menubar,tearoff = 0)
menubar.add_cascade(label="File", menu=filemenu)
filemenu.add_command(label="Standard",command=standard)
filemenu.add_command(label="Scientific",command = scientific)
filemenu.add_separator()
filemenu.add_command(label="Exit",command=iexit)

editmenu = Menu(menubar,tearoff = 0)
menubar.add_cascade(label="Edit", menu=editmenu)
editmenu.add_command(label="Cut")
editmenu.add_separator()
editmenu.add_command(label="Copy")
editmenu.add_separator()
editmenu.add_command(label="Paste")

helpmenu = Menu(menubar,tearoff = 0)
menubar.add_cascade(label="Help", menu=helpmenu)
helpmenu.add_command(label="view help",command=lambda:tkinter.messagebox.showinfo("Hello User..","You already don't need my help! "))


frm.config(menu=menubar)



frm.mainloop()
