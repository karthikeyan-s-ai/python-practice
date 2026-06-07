#count the number of odd and even number between 1to10 
#sample output:even:5,odd:5
even_count=0
odd_count=0
for i in range(1,11):
    if(i%2==0):
        even_count=even_count+1
    else:
        odd_count=odd_count+1
print(even_count)
print(odd_count)
