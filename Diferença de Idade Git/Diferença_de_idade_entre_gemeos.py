import math

print('Se dois irmãos  gêmeos nascessem e um deles fosse  mandado para o espaço, qual seria a diferença de  idade entre eles em determinada quantidade de  anos?')

num1 = float (input("Informe a rapidez do foguete(% da velocidade da luz no vácuo):  "))

num2 = float (input("Informe o tempo de movimento(anos): "))

num3 = (num1/100)*300000000
#rap fog vel

if num3 > 100:
    input('Escolha outro valor')

num4 = math.sqrt(1-(num3/300000000)) 

num5 = num2 / num4
#temp repouso

num6 = (num2 / num4) - num2
#temp mais


print('Idade do Irmão: ' + str(round(num5))) 
print('Diferença de Idade: ' + str(round(num6)))
print('Sua Idade: ' + str(round(num2)))


import matplotlib.pyplot as plt
import matplotlib.image as mpimg

if num5 >= 100: 
    img = mpimg.imread('caveira.png')
    print('Seu irmão está morto!!!')
    
elif 60 <= num5 <100: 
    img = mpimg.imread('idoso.png')    
    print('Seu irmão está velhinho!!!')
    
elif 30 <= num5 <60:
    img = mpimg.imread('adulto.png')    
    print('Seu irmão é adulto!!!')
    
elif 18 <= num5 <30: 
    img = mpimg.imread('jovemadulto.png')
    print('Seu irmão é um jovem adulto!!!')

elif 10 <= num5 <18: 
    img = mpimg.imread('adolescente.png')  
    print('Seu irmão é um adolescente!!!')

elif 4 <= num5 <10:
    img = mpimg.imread('criança.png')  
    print('Seu irmão é uma criança!!!')
    
elif 0 <= num5 <4:
    img = mpimg.imread('bebê.png')
    print('Seu irmão é um bebê!!!')
    


imgplot = plt.imshow(img)
plt.show()