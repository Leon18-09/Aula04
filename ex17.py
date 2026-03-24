import time
import winsound
cont = 10
while cont > 0:
    print(f'Contagem: {cont}')
    cont -= 1
    time.sleep(0.5)
    winsound.Beep(3000, 100)
print('fim')    