def cal():

    print('welcoem to the calculaitor app')
    while True:
        try:
            number1=int(input('enter a number '))
            number2=int(input('enter the second number '))
        except ValueError:
            print('enter numbers in this calculaitor ')

        choose=input('pleas choose +,-,*,/ ')

        try:
            if choose=='+':
                print(number1+number2)

            elif choose=='-':
                print(number1-number2)

            elif choose=='*':
                print(number1*number2)

            elif choose=='/':
                print(number1/number2)

            else:
                raise ValueError('pleas enter +,-,*,/')
        except ZeroDivisionError:
            print('zero cant be used to diveide')
        a=input('do you want to continue using the app? enter yes or no  ').lower()

        try:
            if a=='yes':
                cal()
            elif a=='no':
                break
            else:
                raise ValueError('pleas enter yes or no')
        except ValueError:
            print('pleas enter valid input')

cal()
            
                
            





   



    
