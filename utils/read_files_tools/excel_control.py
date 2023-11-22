import json

import openpyxl
import xlrd
from xlutils.copy import copy

from common.setting import ensure_path_sep


def get_excel_data(sheet_name: str, case_name: any) -> list:
    """
    读取 Excel 中的数据
    :param sheet_name: excel 中的 sheet 页的名称
    :param case_name: 测试用例名称
    :return:
    """
    res_list = []

    excel_dire = ensure_path_sep("\\data\\TestLogin.xls")
    work_book = xlrd.open_workbook(excel_dire, formatting_info=True)

    # 打开对应的子表
    work_sheet = work_book.sheet_by_name(sheet_name)
    # 读取一行
    idx = 0
    for one in work_sheet.col_values(0):
        # 运行需要运行的测试用例
        if case_name in one:
            req_body_data = work_sheet.cell(idx, 9).value
            resp_data = work_sheet.cell(idx, 11).value
            res_list.append((req_body_data, json.loads(resp_data)))
        idx += 1
    return res_list


def set_excel_data(sheet_index: int) -> tuple:
    """
    excel 写入
    :return:
    """
    excel_dire = '../data/TestLogin.xls'
    work_book = xlrd.open_workbook(excel_dire, formatting_info=True)
    work_book_new = copy(work_book)

    work_sheet_new = work_book_new.get_sheet(sheet_index)
    return work_book_new, work_sheet_new


class OperatorExcel:

    def __init__(self, excel_path):
        self.excel_path = excel_path

    def read_all_excel(self, sheet_name):
        """
        读取Excel表格中的内容
        :param file_name: 目标Excel路径
        :param sheet_name: 对应的sheet页
        :return: 二维数组；Excel表中所有数据【不包括第一行，标题行】
        """
        excel_content = []

        wb = openpyxl.load_workbook(self.excel_path, False)
        sheet = wb[sheet_name]

        for row in sheet.rows:
            row_content = []
            for cell in row:
                row_content.append(cell.value)
            excel_content.append(row_content)

        del excel_content[0]
        return excel_content

    @staticmethod
    def read_certain_row(file_name, sheet_name, row):
        """
        读取Excel表格中某一行的数据
        :param file_name: 目标Excel路径
        :param sheet_name:
        :param row:  int,要读取的行
        :return: 数组  Excel表格中某一行数据
        """
        wb = openpyxl.load_workbook(file_name, read_only=False)
        sheet = wb[sheet_name]

        row_content = []
        for cell in sheet[row]:
            row_content.append(cell.value)

        return row_content

    @staticmethod
    def get_col_by_title(file_name, sheet_name, title):
        """
        从Excel中找到名为title列的index并返回
        :param file_name:
        :param sheet_name:
        :param title: 列名
        :return: int  title在Excel表中的第几列
        """
        wb = openpyxl.load_workbook(file_name, read_only=False)
        sheet = wb[sheet_name]
        col_index = 0
        for cell in sheet[1]:
            col_index = col_index + 1
            if cell.value == title:
                return col_index

    @staticmethod
    def get_excel_row(file_name, sheet_name):
        wb = openpyxl.load_workbook(file_name, read_only=False)
        sheet = wb[sheet_name]
        return sheet.max_row

    @staticmethod
    def write_excel(file_name, sheet_name, content):
        """
        将数据写入到Excel指定的(row, col)中
        :param file_name: 目标Excel路径
        :param sheet_name:
        :param content: 数组；[{'row':'','col':'','text':''}...]
        :return:
        """
        wb = openpyxl.load_workbook(file_name, read_only=False)
        sheet = wb[sheet_name]
        for i in range(0, len(content)):
            item = content[i]
            sheet.cell(int(item['row']), int(item['col']), value=item['text'])
        wb.save(file_name)


if __name__ == '__main__':
    # get_excel_data("异常用例", '111')
    e = OperatorExcel('../../test_case/ai/多多AI小助手 - 问答库.xlsx')
    page_data = e.read_all_excel('行情资讯')

    cn_market_info_case = list()
    en_market_info_case = list()
    for row in page_data:
        if row[0] == '中文' or row[1] == '问题':
            continue
        if row[1] and row[2]:
            cn_market_info_case.append((row[1], row[2]))
        if row[4] and row[5]:
            en_market_info_case.append((row[4], row[5]))
    print(cn_market_info_case)
    print(en_market_info_case)
