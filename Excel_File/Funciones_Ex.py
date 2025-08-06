import openpyxl
from selenium.common import TimeoutException


class FuncionesExcel:

    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def get_row_count(path, sheetname):
        workbook = openpyxl.load_workbook(path)
        sheet = workbook[sheetname]
        return sheet.max_row

    @staticmethod
    def get_column_count(path, sheetname):
        workbook = openpyxl.load_workbook(path)
        sheet = workbook[sheetname]
        return sheet.max_column

    @staticmethod
    def get_row_column_count(tipo_solicitud, path, sheetname):
        try:
            workbook = openpyxl.load_workbook(path)
            sheet = workbook[sheetname]

            if tipo_solicitud == "row":
                return sheet.max_row
            else:
                return sheet.max_column
        except TimeoutException as ex:
            print(ex.msg)
            print("No se pudo obtener el numero de : " + tipo_solicitud)

    @staticmethod
    def read_data(path, sheetname, rownum, columnum):
        workbook = openpyxl.load_workbook(path)
        sheet = workbook[sheetname]
        return sheet.cell(rownum, columnum).value

    @staticmethod
    def write_data(path, sheetname, rownum,columnum, data):
        workbook = openpyxl.load_workbook(path)
        sheet = workbook[sheetname]
        sheet.cell(row=rownum, column=columnum).value = data
        workbook.save(path)

    @staticmethod
    def read_write_data(path, tipo_solicitud, sheetname, rownum, columnum, data):
        try:
            workbook = openpyxl.load_workbook(path)
            sheet = workbook[sheetname]

            if tipo_solicitud == "read":
                return sheet.cell(row=rownum, column=columnum).value
            else:
                sheet.cell(row=rownum, column=columnum).value = data
                workbook.save(path)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se pudo realizar la accion: " + tipo_solicitud)
