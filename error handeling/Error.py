try:
    number1=int(input('enter a number wich you want to diveide 10 with'))
    d=10/number1
    print(d)
except ZeroDivisionError:
    print('you can not diveide number by 0')

try:
    age=int(input('whats youre age?'))
    print(age)
except ValueError:
    print('you must enter a number')

