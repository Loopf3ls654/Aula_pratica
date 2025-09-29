import sys
from PySide6 import QtWidgets
from ui_FormCadastroprod import Ui_FormCadastroProd
from Produto import Produto

class CadastroProduto(QtWidgets.QMainWindow,Ui_FormCadastroProd):
    def __init__(self):
        super(CadastroProduto,self).__init__()
        self.setupUi(self)   
        self.comboBoxCategoria.addItems(["selecione...","Informatica","sapatos,","roupas"])
        self.pushButtonGravar.clicked.connect(self.gravar)
        self.lista_produtos = [] #criando uma lista de produtos

    def gravar(self):
        nome = self.lineEditNome.text()
        categoria = self.comboBoxCategoria.currentText()
        valor = self.lineEdit_valor.text()
        produto = Produto(nome,categoria,valor)
        self.lista_produtos.append(produto)
        self.monttable()
    
    def monttable(self):
        linha = 0
        #definindo a quantidade de linhas qu a tabela vai ter (tamanho da lista)
        #a função len retorna a quantidade de elementos que tem na lista
        self.tableWidget.setRowCount(len(self.lista_produtos))
        #percorrendo a lista e adicionando os  elementos na tabela 
        for p in self.lista_produtos:
            self.tableWidget.setItem(linha,0,QtWidgets.QTableWidgetItem(p.nome))
            self.tableWidget.setItem(linha,1,QtWidgets.QTableWidgetItem(p.categoria))
            self.tableWidget.setItem(linha,2,QtWidgets.QTableWidgetItem(p.valor))
            linha +=1                                                        

app = QtWidgets.QApplication(sys.argv)
window = CadastroProduto()
window.show()
app.exec()

    