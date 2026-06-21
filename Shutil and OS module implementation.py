import os
import shutil
os.getcwd()
print('make sure the needed copy folder is in the same path where need to be copied')
a=input('path of the file where need to be copy:-')
os.chdir(a)
os.listdir()
b=input('name of the copy folder:-')
c=input('name you want in the copied folder:-')

while (a:=input('Enter cases names like (0.1,0.5 etc.) stop to stop:-')).lower()!='stop':
    shutil.copytree(f'{b}',f'{c}{a}')
