# var1=1
# var2=0
# print(var1/var2)
#ZeroDivisionError

#ValueError
#TypeError
def funcionA():
    try:
        var=int(input("Ingrese el valor: "))
        assert var>0,"Solo se permiten numeros positivos"
        if var==5:
            raise ZeroDivisionError("El numero 5 no es valido")
        return var
    except AssertionError as e:
        print(e)
        print("ha habido un AssertionError")
    except ValueError as e:
        print(e)
        print("ha habido un ValueError")
    except ZeroDivisionError as e:
        print(e)
        print("ha habido un ZeroDivisionError")
    except:
        print("ha habido un Error")
    finally:
        print("Esto siempre se ejecuta")
funcionA()
