letrasDni = ('T','R','W','A','G','M','Y','F','P','D','X','B','N','J','Z','S','Q','V','H','L','C','K','E')
usuario1 = {"nombre":"Pedro Javier Morales",  "direccion": "Flores 36 8º 2º", "tfn":["+0034345345345"],"compras":[1234,423,23]}
usuario2 = {"nombre":"Maite Lopez Miravet", "direccion":"Balmes 31 1º 2º","tfn":["+0034234234235","+0034239999235"],"compras":[12344]}
usuario3 = {"nombre":"Marta Garcia Suarez",  "direccion":"Valencia 21 3º 1º","tfn": ["+0075766576575"],"compras":[34,423,23,6]}
usuarios = {"47474747X":usuario1,"24536425T":usuario2,"76767676H":usuario3}
cabecera="{:12}{:25}{:20}{:20}{:15}\n".format("DNI","Nombre","Direccion","Tfn","Total Compras")

menu00="Welcome to the User Management Program".center(50,"*")+"\n\n1)Create User\n2)Modify User\n3)Show Users\n4)Find User\n5)List Users\n6)Exit"
menu04="1)Find by DNI\n2)Find by Name\n3)Go Back"
menu05="1)List Users by DNI\n2)List Users by Name\n3)List Users by Address\n4)List Users by Total Purchase\n5)Go Back"
menu02="1)Edit Direction\n2)Add Tfn\n3)Remove Tfn\n4)Go back"
menu01="1)Enter Dni\n2)Enter Name\n3)Enter Adress\n4)Enter Tfn\n5)Print User\n6)Save User\n7)Go Back"
flg_01=False
flg_00=True
flg_05=False
flg_04=False
salir=False
while not salir:
    while flg_00:
        print(menu00)
        opc=input("Option:")
        if not opc.isdigit():
            print("Opcion no numerica")
            input("Enter to continue")
        elif not int(opc) in range (1,7):
            print("Opcion no valida")
            input("Enter to continue")
        else:
            opc=int(opc)
            if opc==1:
                tfn_list = []
                dni = ""
                nombre = ""
                direccion = ""
                tfn = ""
                flg_01=True
                while flg_01:
                    print(menu01)
                    opc = input("Opcion")
                    if not opc.isdigit():
                        print("Opcion invalida")
                        input("Enter to continue")
                    elif not int(opc) in range(1, 8):
                        print("Opcion invalida")
                        input("Enter to continue")
                    else:
                        opc = int(opc)
                        if opc == 1:
                            dni_ok = False
                            while not dni_ok:
                                dni = input("Dni sin la letra")
                                if len(dni) != 8:
                                    print("Escribe bien el dni")
                                    input("Enter to continue")
                                elif not dni.isdigit():
                                    print("Escribe bien el dni sin la letra")
                                    input("Enter to continue")
                                else:
                                    letra_dni = int(dni) % 23
                                    dni = dni + letrasDni[letra_dni]
                                    print(dni)
                                    dni_ok = True
                        elif opc == 2:
                            nombre = ""
                            while nombre == "":
                                nombre = input("nombre")
                        elif opc == 3:
                            direccion = ""
                            while direccion == "":
                                direccion = input("direccion")
                        elif opc == 4:
                            tfn = ""
                            while tfn == "":
                                tfn = input("tfn")
                            tfn_list.append(tfn)
                        elif opc == 5:
                            datos = ""
                            datos = "Dni:{}\nNombre: {}\nDireccion: {}\nTelefono: {}".format(dni, nombre, direccion,tfn_list)
                            print(datos)
                            input("")
                        elif opc == 6:
                            nuevo_contacto = {dni: {"nombre": nombre, "direccion": direccion, "tfn": tfn_list, "compras": []}}
                            usuarios.update(nuevo_contacto)
                            nuevo_contacto=""
                        elif opc == 7:
                            flg_01 = False
            elif opc==2:
                datos = ""
                lista_dni=list(usuarios.keys())
                for i in range(1,len(lista_dni)+1):
                    datos = datos + "{:1}{:2}{:10} - {:}\n".format(str(i),")",lista_dni[i-1], usuarios[lista_dni[i-1]]["nombre"])
                datos+= "{:1}{:2}{:}".format(len(usuarios)+1,")","Go Back")
                print(datos)
                opc = input("Option:")
                if not opc.isdigit():
                    print("Opcion no numerica")
                    input("Enter to continue")
                elif not int(opc) in range(1, len(lista_dni)+2):
                    print("Opcion no valida")
                    input("Enter to continue")
                else:
                    opc = int(opc)
                    if opc == len(lista_dni)+1:
                        flg_edit_contact = False
                    else:
                        print("Editamos el usuario {}".format(usuarios[lista_dni[opc-1]]["nombre"]))
                        flg_edit_contact=True
                        while flg_edit_contact:
                            dni_modificar=[]
                            print(menu02)
                            opc_edit = input("Option:")
                            if not opc_edit.isdigit():
                                print("Opcion no numerica")
                                input("Enter to continue")
                            elif not int(opc_edit) in range(1, 5):
                                print("Opcion no valida")
                                input("Enter to continue")
                            else:
                                opc_edit = int(opc_edit)
                                if opc_edit==1:
                                    nueva_direccion="patata"
                                    usuarios[lista_dni[opc - 1]]["direccion"]=nueva_direccion
                                elif opc_edit==2:
                                    telfono_agregar="654367894"
                                    usuarios[lista_dni[opc - 1]]["tfn"].append(telfono_agregar)
                                elif opc_edit==3:
                                    flg_remove_tfn=True

                                    while flg_remove_tfn:
                                        telefonos = usuarios[lista_dni[opc - 1]]["tfn"]
                                        menu_borrar_tel = "Borrar Telefono".center(20, "*")+"\n"
                                        contador=0
                                        for i in range(1,len(telefonos)+1):
                                            menu_borrar_tel+="{}) {}\n".format(i,usuarios[lista_dni[opc - 1]]["tfn"][i-1])
                                        menu_borrar_tel+="{}) {}".format(i+1,"Go Back")
                                        print(menu_borrar_tel)
                                        opc_borrar=input("Opcion")
                                        if not opc_borrar.isdigit():
                                            print("Opcion no valida")
                                            input("Enter to continue")
                                        elif not int(opc_borrar) in range(1, i+2):
                                            print("Opcion fuera de rango")
                                            input("Enter to continue")
                                        else:
                                            opc_borrar=int(opc_borrar)
                                            if opc_borrar==i+1:
                                                flg_remove_tfn=False
                                                print("saliendo")
                                            else:
                                                usuarios[lista_dni[opc - 1]]["tfn"].pop(opc_borrar-1)
                                elif opc_edit==4:
                                    flg_edit_contact=False

            elif opc==3:
                datos = ""
                for dni in usuarios:
                    suma_compras = 0
                    for compra in usuarios[dni]["compras"]:
                        suma_compras += compra
                    if len(usuarios[dni]["tfn"]) == 0:
                        datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],
                                                                             usuarios[dni]["direccion"],
                                                                             "",
                                                                             str(suma_compras))
                        str(suma_compras)
                    else:
                        datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],
                                                                             usuarios[dni]["direccion"],
                                                                             usuarios[dni]["tfn"][0],
                                                                             str(suma_compras))
                        str(suma_compras)
                    if len(usuarios[dni]["tfn"]) > 1:
                        for i in range(1, len(usuarios[dni]["tfn"])):
                            datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "", "",
                                                                                      usuarios[dni]["tfn"][
                                                                                          i], "", "")
                    datos = datos + "*" * 90 + "\n"
                print(cabecera + datos)

            elif opc==4:
                flg_04 = True
                while flg_04:
                    print(menu04)
                    opc = input("Option:")
                    if not opc.isdigit():
                        print("Opcion no numerica")
                        input("Enter to continue")
                    elif not int(opc) in range(1, 4):
                        print("Opcion no valida")
                        input("Enter to continue")
                    else:
                        opc = int(opc)
                        if opc==1:
                            dni_buscar=input("Cual DNI desea buscar")
                            lista_dni_buscar=[]
                            for dni in usuarios:
                                if dni_buscar in dni:
                                    lista_dni_buscar.append(dni)
                                    datos = ""
                                    for dni in lista_dni_buscar:
                                        suma_compras = 0
                                        for compra in usuarios[dni]["compras"]:
                                            suma_compras += compra
                                        datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],usuarios[dni]["direccion"],usuarios[dni]["tfn"][0],str(suma_compras))
                                        str(suma_compras)
                                        if len(usuarios[dni]["tfn"]) > 1:
                                            for i in range(1, len(usuarios[dni]["tfn"])):
                                                datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "","",usuarios[dni]["tfn"][i],"", "")
                                        datos = datos + "*" * 90 + "\n"
                            print(cabecera + datos)
                            input()
                        if opc==2:
                            flg_buscar_nombre=True
                            while flg_buscar_nombre:
                                datos = ""
                                menu_buscar_nombre="Buscar nombre".center(12,"*")+"\n"
                                contador=0
                                for dni in usuarios:
                                    contador+=1
                                    menu_buscar_nombre=menu_buscar_nombre+"{}) {}\n".format(contador,usuarios[dni]["nombre"])
                                menu_buscar_nombre=menu_buscar_nombre+"{}) {}".format(contador+1,"Go Back")
                                print(menu_buscar_nombre)
                                opc = input("Option:")
                                if not opc.isdigit():
                                    print("Opcion no numerica")
                                    input("Enter to continue")
                                elif not int(opc) in range(1, len(usuarios)+2):
                                    print("Opcion no valida")
                                    input("Enter to continue")
                                else:
                                    opc = int(opc)
                                    if opc==len(usuarios)+1:
                                        flg_buscar_nombre=False
                                    else:
                                        datos = ""
                                        contador=0
                                        for dni in usuarios:
                                            contador=contador+1
                                            if opc==contador:
                                                suma_compras = 0
                                                for compra in usuarios[dni]["compras"]:
                                                    suma_compras += compra
                                                datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],
                                                                                                     usuarios[dni]["direccion"],
                                                                                                     usuarios[dni]["tfn"][0],
                                                                                                     str(suma_compras))
                                                str(suma_compras)
                                                if len(usuarios[dni]["tfn"]) > 1:
                                                    for i in range(1, len(usuarios[dni]["tfn"])):
                                                        datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "", "",
                                                                                                                  usuarios[dni]["tfn"][
                                                                                                                      i], "", "")
                                                datos = datos + "*" * 90 + "\n"
                                        print(cabecera + datos)
                                        input()
                        elif opc==3:
                            flg_04=False
            elif opc==5:
                #menu list users
                flg_05=True
                while flg_05:
                    print(menu05)
                    opc=input("Option:")
                    if not opc.isdigit():
                        print("Opcion no numerica")
                        input("Enter to continue")
                    elif not int(opc) in range (1,6):
                        print("Opcion no valida")
                        input("Enter to continue")
                    else:
                        opc=int(opc)
                        if opc==1:
                            #print("list users bby dni")
                            lista_dni=list(usuarios.keys())
                            for pasada in range(len(lista_dni)-1):
                                for i in range (len(lista_dni)-1-pasada):
                                    if lista_dni[i]>lista_dni[i+1]:
                                        aux=lista_dni[i]
                                        lista_dni[i]=lista_dni[i+1]
                                        lista_dni[i+1]=aux
                            print(lista_dni)
                            datos=""
                            for dni in lista_dni:
                                suma_compras = 0
                                for compra in usuarios[dni]["compras"]:
                                    suma_compras += compra
                                datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],usuarios[dni]["direccion"],usuarios[dni]["tfn"][0],str(suma_compras))
                                str(suma_compras)
                                if len(usuarios[dni]["tfn"]) > 1:
                                    for i in range(1, len(usuarios[dni]["tfn"])):
                                        datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "", "",usuarios[dni]["tfn"][i], "", "")
                                datos = datos + "*" * 90 + "\n"
                            print(cabecera + datos)
                        elif opc==2:
                            #print("list users by name")
                            lista_dni = list(usuarios.keys())
                            for pasada in range(len(lista_dni) - 1):
                                for i in range(len(lista_dni) - 1 - pasada):
                                    if usuarios[lista_dni[i]]["nombre"]>usuarios[lista_dni[i+1]]["nombre"]:
                                        aux = lista_dni[i]
                                        lista_dni[i] = lista_dni[i + 1]
                                        lista_dni[i + 1] = aux
                            print(lista_dni)
                            datos = ""
                            for dni in lista_dni:
                                suma_compras = 0
                                for compra in usuarios[dni]["compras"]:
                                    suma_compras += compra
                                datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],
                                                                                     usuarios[dni]["direccion"],
                                                                                     usuarios[dni]["tfn"][0],
                                                                                     str(suma_compras))
                                str(suma_compras)
                                if len(usuarios[dni]["tfn"]) > 1:
                                    for i in range(1, len(usuarios[dni]["tfn"])):
                                        datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "", "",
                                                                                                  usuarios[dni]["tfn"][
                                                                                                      i], "", "")
                                datos = datos + "*" * 90 + "\n"
                            print(cabecera + datos)
                        elif opc==3:
                            lista_dni = list(usuarios.keys())
                            for pasada in range(len(lista_dni) - 1):
                                for i in range(len(lista_dni) - 1 - pasada):
                                    if usuarios[lista_dni[i]]["direccion"] > usuarios[lista_dni[i + 1]]["direccion"]:
                                        aux = lista_dni[i]
                                        lista_dni[i] = lista_dni[i + 1]
                                        lista_dni[i + 1] = aux
                            print(lista_dni)
                            datos = ""
                            for dni in lista_dni:
                                suma_compras = 0
                                for compra in usuarios[dni]["compras"]:
                                    suma_compras += compra
                                datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],
                                                                                     usuarios[dni]["direccion"],
                                                                                     usuarios[dni]["tfn"][0],
                                                                                     str(suma_compras))
                                str(suma_compras)
                                if len(usuarios[dni]["tfn"]) > 1:
                                    for i in range(1, len(usuarios[dni]["tfn"])):
                                        datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "", "",
                                                                                                  usuarios[dni]["tfn"][
                                                                                                      i], "", "")
                                datos = datos + "*" * 90 + "\n"
                            print(cabecera + datos)
                        elif opc==4:
                            lista_dni = list(usuarios.keys())
                            diccionario_compras={}
                            for dni in lista_dni:
                                diccionario_compras[dni] = 0
                                for compra in usuarios[dni]["compras"]:
                                    diccionario_compras[dni]=diccionario_compras[dni]+compra

                            for pasadas in range(len(lista_dni) - 1):
                                for i in range(len(lista_dni) - 1 - pasadas):
                                    if diccionario_compras[lista_dni[i]] < diccionario_compras[lista_dni[i + 1]]:
                                        aux = lista_dni[i]
                                        lista_dni[i] = lista_dni[i + 1]
                                        lista_dni[i + 1] = aux

                            datos = ""

                            for dni in lista_dni:
                                suma_compras = 0
                                for compra in usuarios[dni]["compras"]:
                                    suma_compras += compra
                                datos = datos + "{:12}{:25}{:20}{:20}{:15}\n".format(dni, usuarios[dni]["nombre"],
                                                                                     usuarios[dni]["direccion"],
                                                                                     usuarios[dni]["tfn"][0],
                                                                                     str(suma_compras))
                                str(suma_compras)
                                if len(usuarios[dni]["tfn"]) > 1:
                                    for i in range(1, len(usuarios[dni]["tfn"])):
                                        datos = datos + "{:12}{:25}{:20}{:20}{:25}{:15}\n".format("", "", "",
                                                                                                  usuarios[dni]["tfn"][
                                                                                                      i], "", "")
                                datos = datos + "*" * 90 + "\n"
                            print(cabecera + datos)
                        elif opc==5:
                            flg_05=False
            elif opc==6:
                #exit
                flg_00=False
                salir=True