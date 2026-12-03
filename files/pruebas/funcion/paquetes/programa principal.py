import mis_funciones
import paquete1.mis_funciones2
from paquete1.mis_funciones2 import funcionB,funcion_saludar
import paquete1.mis_funciones2 as m
var1=100
var2=200
print(mis_funciones.mi_suma(var1,var2))
paquete1.mis_funciones2.funcion_saludar()
paquete1.mis_funciones2.funcionB()
funcionB()
funcion_saludar()
m.funcion_saludar()
m.funcionB()