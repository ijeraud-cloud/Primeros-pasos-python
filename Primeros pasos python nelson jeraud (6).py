#Codigo principal

sum=0 

for i in range (0,10,2):
    print("Escriba el numero" + str(i+1)+".")
    num=int(input())
    sum=sum+num
    
print("la sumatoria total es:"+ str(sum))