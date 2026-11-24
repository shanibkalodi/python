name_input=input("enter a list of names separated by spaces:")
names=name_input.split()
count_a=''.join(names).lower().count('a')
print("total occurance of'a':",count_a)