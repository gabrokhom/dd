# Writing the file
file=open('bbq.txt','w')
file.write('my first txt file\n')
file.write('my name is gabe')
file.close()

# Reading the file
file=open('bbq.txt','r')
cont=file.read()
print(cont)
file.close()

# Adding the value
file=open('bbq.txt','a')
file.write('\n this line is apended')
file.close()

with open("myfile.txt","w") as file:
    file.write("this is my new file\n")
