letrasDni = ('T','R','W','A','G','M','Y','F','P','D','X','B','N','J','Z','S','Q','V','H','L','C','K','E')
menu01="1)Enter Dni\n2)Enter Name\n3)Enter Adress\n4)Enter Tfn\n5)Print User\n6)Save User\n7)Go Back"
flg_menu01=True
salir=False
while not salir:
    tfn_list=[]
    dni=""
    nombre=""
    direccion=""
    tfn=""
    while flg_menu01:
        print(menu01)
        opc=input("Opcion")
        if not opc.isdigit():
            print("Opcion invalida")
            input("Enter to continue")
        elif not int(opc) in range(1,8):
            print("Opcion invalida")
            input("Enter to continue")
        else:
            opc=int(opc)
            if opc==1:
                dni_ok=False
                while not dni_ok:
                    dni=input("Dni sin la letra")
                    if len(dni)!=8:
                        print("Escribe bien el dni")
                        input("Enter to continue")
                    elif not dni.isdigit():
                        print("Escribe bien el dni sin la letra")
                        input("Enter to continue")
                    else:
                        letra_dni=int(dni)%23
                        dni=dni+letrasDni[letra_dni]
                        print(dni)
                        dni_ok = True
            elif opc==2:
                nombre=""
                while nombre=="":
                    nombre=input("nombre")
            elif opc==3:
                direccion=""
                while direccion=="":
                    direccion=input("direccion")
            elif opc==4:
                tfn=""
                while tfn=="":
                    tfn=input("tfn")
                tfn_list.append(tfn)
            elif opc==5:
                datos=""
                datos="Dni:{}\nNombre: {}\nDireccion: {}\nTelefono: {}".format(dni,nombre,direccion,tfn_list)
                print(datos)
                input("")
            elif opc==6:
                nuevo_contacto= {dni: {"nombre": nombre, "direccion": direccion,"tfn": tfn_list, "compras": []}}

            else opc==7:
                menu01=False

