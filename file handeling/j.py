from datetime import datetime

while True:
    print('welcoem to journal app here you have these options:\n 1. add a text\n 2. read the text(s)\n 3. close the app')
    answer=input('wich one do you wanna choose? ')


    if answer=='1':
        a1=input('pleas enter youre entery ')
        with open('myjournal.txt','a') as file:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f'{date}-{a1}\n')
            print('youre entery has been saved! ')

    elif answer=='2':
        with open('myjournal.txt','r') as file:
            a2=file.read()
            print(f'your contents are:\n {a2}')

    elif answer=='3':
        print('app is closed')
        break
            






    