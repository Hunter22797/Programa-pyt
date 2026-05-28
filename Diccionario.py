inventario = {1:"Esferos",2:"Cuadernos",3:"Lapices",4:"Cartulinas",5:"Hojas en blanco",6:"Clips",}
precios =  {"1":2500,"2":5000,"3":700,"4":800,"5":500,"6":2000}
print(f"Buenas tardes, el establecimiento presenta los siguientes productos para la compra{inventario}")
orden = input ("Inserte el numero del producto que desea comprar")
if orden == "1":
    print(inventario[1])
    print(f"El precio por unidad es de {precios["1"]}")
    precio1 = (precios["1"])
    cantidad1 = int (input ("¿Cuantos productos desea ordenar?") )
    total = (cantidad1*precio1)
    import random
    aleatorio = random.randint(1,5)
    print(aleatorio)
    if aleatorio == 1 and total>20000:
        descuento = total*0.15
        print(f"El total de su compra es de {descuento} por {cantidad1} de {inventario[1]} añadiendo un descuento del 15%")
    else:
        print (f"El total de su compra es de {total} por {cantidad1} de {inventario[1]}")
elif orden == "2":
    print(inventario[2])
    print(f"El precio por unidad es de {precios["2"]}")
    precio2 = (precios["2"])
    cantidad2 = int (input ("¿Cuantos productos desea ordenar?") )
    total = (cantidad2*precio2)
    import random
    aleatorio = random.randint(1,5)
    print(aleatorio)
    if aleatorio == 2 and total>50000:
        descuento = total*0.15
        print(f"El total de su compra es de {descuento} por {cantidad2} de {inventario[2]} añadiendo un descuento del 15%")
    else:
        print (f"El total de su compra es de {total} por {cantidad2} de {inventario[2]}")
elif orden == "3":
    print(inventario[3])
    print(f"El precio por unidad es de {precios["3"]}")
    precio3 = (precios["3"])
    cantidad3 = int (input ("¿Cuantos productos desea ordenar?") )
    total = (cantidad3*precio3)
    import random
    aleatorio = random.randint(1,5)
    print(aleatorio)
    if aleatorio == 3 and total>13000:
        descuento = total*0.15
        print(f"El total de su compra es de {descuento} por {cantidad3} de {inventario[3]} añadiendo un descuento del 15%")
    else:
        print (f"El total de su compra es de {total} por {cantidad3} de {inventario[3]}")
elif orden == "4":
    print(inventario[4])
    print(f"El precio por unidad es de {precios["4"]}")
    precio4 = (precios["4"])
    cantidad4 = int (input ("¿Cuantos productos desea ordenar?") )
    total = (cantidad4*precio4)
    import random
    aleatorio = random.randint(1,5)
    print(aleatorio)
    if aleatorio == 4 and total>15000:
        descuento = total*0.15
        print(f"El total de su compra es de {descuento} por {cantidad4} de {inventario[4]} añadiendo un descuento del 15%")
    else:
        print (f"El total de su compra es de {total} por {cantidad4} de {inventario[4]}")
elif orden == "5":
    print(inventario[5])
    print(f"El precio por unidad es de {precios["5"]}")
    precio5 = (precios["5"])
    cantidad5 = int (input ("¿Cuantos productos desea ordenar?") )
    total = (cantidad5*precio5)
    import random
    aleatorio = random.randint(1,5)
    print(aleatorio)
    if aleatorio == 5 and total>10000:
        descuento = total*0.15
        print(f"El total de su compra es de {descuento} por {cantidad5} de {inventario[5]} añadiendo un descuento del 15%")
    else:
        print (f"El total de su compra es de {total} por {cantidad5} de {inventario[5]}")
elif orden == "6":
    print(inventario[6])
    print(f"El precio por unidad es de {precios["6"]}")
    precio6 = (precios["6"])
    cantidad6 = int (input ("¿Cuantos productos desea ordenar?") )
    total = (cantidad6*precio6)
    import random
    aleatorio = random.randint(1,5)
    print(aleatorio)
    if aleatorio == 6 and total>22000:
        descuento = total*0.15
        print(f"El total de su compra es de {descuento} por {cantidad6} de {inventario[6]} añadiendo un descuento del 15%")
    else:
        print (f"El total de su compra es de {total} por {cantidad6} de {inventario[6]}")
else:
    print("El producto elegido no existe, gracias por su compra, lo esperamos en otra ocasion")