password='Ram123!'
print(type(password))
username=''
import string
string=string.punctuation
print(string)
if len(password)>8:
    print('valid')
else:
    print('invalid')
# count
student_grades={'Ram':'C','shyam':'A+','Hari':'B+','Sita':'A+'}
result=list(student_grades.values  
()).count('A+')
print(result)
fruits_name='orange'
print(fruits_name.count('0'))
#replace method
list=['ram','shyam','gita']
#append extend insert
list[0]='shyam'
print(list)
#replace 
# fruits_name='orange'
# result=fruits_name.replace('oR','A')
# print(result)
#Points to memember
# needs to be together
# multiple to one and viceversa is possible
# works only when it finds right character but still executes when not found



#maketrans
fruits_name='orange'
result=fruits_name.replace('oR','AA')
print(result)
