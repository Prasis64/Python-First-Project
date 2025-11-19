sentence='I love south indian movies'
step1=sentence.title()
print(step1)
step2=step1.split()
print(step2)
print(' '.join(step2[::-1]))

#Challenge 1
username= input("Enter your full name:")
step1=username.lower()
step2=step1.split()
print('_'.join(step2[::-1]))