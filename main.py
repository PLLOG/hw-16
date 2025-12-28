from tkinter import *

def calculate():
    str_of_nums=entry_of_user.get()
    list_of_nums=str_of_nums.split(' ')
    sum_of_nums=1
    for i in list_of_nums:
        sum_of_nums*= int(i)**0.5
    label2.config(text='Вывод: '+str(sum_of_nums))
root = Tk()

label = Label(root,text = 'Вводите числа через пробел чтобы узнать произведение их квадратов')
label.pack()

label2=Label(root, text='Вывод:')
label2.pack()

entry_of_user = Entry(root)
entry_of_user.pack()

button = Button(root,text='Рассчитать',command=calculate)
button.pack()

root.title('SqRootSum')
root.mainloop()
