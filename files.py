#create a file
myfile = open('myfile.txt','w')
#printing filename
print('Name:' , myfile.name)
#checking if file is closed
print('Is closed', myfile.closed)
print('is open', myfile.mode)
#writing to file
myfile.write('Its Monday its going to be a hectic day \n')
myfile.write('Monday motivation : Do not stress my child , Friday is tomorrow \n')
#closing file
myfile.close()
print('is closed' , myfile.closed)
myfile =open('myfile.txt', 'a')
myfile.write('Keep going my child')
myfile.close()

#Read from file
myfile =open('myfile.txt', 'r+')
text= myfile.read(200)
print('File content\n' , text)

myfile = open('myhobbies.txt','w')
myfile.write('Lauren-Lee Diegaardt 19 \n')
myfile.write('Listening to music \n')
myfile.write('Dancing \n')
myfile.write('Reading \n')
myfile.write('Sleeping \n')
myfile.write('Hockey')
myfile.close()





