femboy_list = ['femboy','pavlo','chylki','probka']

try :
    index = int(input("введіть число(від 1 до кінця масиву)")) -1
    print(femboy_list[index])

except ValueError:
    print('треба вивести число')  
except IndexError:
    print('нема такого номера')  
