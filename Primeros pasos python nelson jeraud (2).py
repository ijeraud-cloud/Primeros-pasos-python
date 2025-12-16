# codigo

sum=0 
print("Digite una cantidad de numeros para sumar:")
cantidad=int(input())

for i in range (cantidad):
    
    print("digite el numero" + str(i+1)+":")
    numerito=int(input())
    sum=sum+numerito
    print("la sumatoria total es :"+ str (sum))