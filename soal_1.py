#input
try :
    suhu = float(input("Inputkan besaran Suhu :"))
except ValueError as e:
    print("Error :",)
    exit()
format_suhu = input("Format suhu(C/f/k) :")
konversi_suhu = input("Format konversi(C/f/k) :")
hasil = ""


#process

#x adalah suhu
#y adalah format suhu
#z adalah konversi suhu
def konversiSuhu(x, y, z) : 
    global hasil
    #cek kondisi untuk celcius ke farenheit
    if y == 'c' and z == 'f' :
        f = (9/5) * x + 32
        hasil = f'{f}{z.upper()}'
    #cek kondisi untuk celciys ke kelvin
    elif y == 'c' and z == 'k' :
        k = x + 273.15
        hasil = f'{k}{z.upper()}'
        #farenheit ke celcius
    elif y == 'f' and z == 'c' :
        c = (x-32) * (5/9)
        hasil = f'{c}{z.upper()}'
    #farenheit ke kelvin
    elif y == 'f' and z == 'k' :
        k = (5/9) * x + 459.67
        hasil = f'{k}{z.upper()}'
    #kelvin ke celcius
    elif y == 'k' and z == 'c' :
        c = x - 273.15
        hasil = f'{c}{z.upper()}'
    #kelvin ke farenheit
    elif y == 'k' and z == 'f' :
        f = (x - 273.15) * (9/5) + 32
        hasil = f'{f}{z.upper()}'
    
    else :
        hasil = "konversi nilai tidak valid"

if(format_suhu == konversi_suhu) :
    hasil = f'{suhu}{format_suhu}'

else :
    konversiSuhu (suhu, format_suhu, konversi_suhu)
#output

print(hasil)