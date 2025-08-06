import unittest
from Funciones_Ex import *

from selenium import webdriver
from Funciones.Funciones import FuncionesGobles

class BaseTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()


    def test01_Obtener_numero_filas(self):
        f = FuncionesGobles(self.driver)
        fe = FuncionesExcel(self.driver)
        f.navegar("https://demoqa.com/text-box",1)
        path = "C://Users//ragomez//PycharmProjects//Curso_selenium//Excel_File//Datos_ok - Excel.xlsx"
        sheetname = "Hoja1"
        filas = fe.get_row_count(path, sheetname)

        for row in range(2, filas+1):
            nombre = fe.read_data(path,sheetname,row, 1)
            email = fe.read_data(path, sheetname, row, 2)
            dir1 = fe.read_data(path, sheetname, row, 3)
            dir2 = fe.read_data(path, sheetname, row, 4)

            f.texto_mejorada("id", "userName", nombre,1)
            f.texto_mejorada("id", "userEmail", email,1)
            f.texto_mejorada("id", "currentAddress", dir1,1)
            f.texto_mejorada("id", "permanentAddress", dir2,1)
            f.click_botton("id","submit",1)

            existe = f.existe_elemento("id", "name",1)
            if existe == "existe":
                print("El elemento se inserto correctamente")
                fe.write_data(path, sheetname, row, 5, "Insertdo")
            else:
                print("No se inserto")
                fe.write_data(path, sheetname, row, 5, "Error")