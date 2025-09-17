from PyQt5 import QtCore, QtGui, QtWidgets
import mariadb
conexao = mariadb.connect(host="localhost", user="root", password="", database="restaurante")
cursor = conexao.cursor()


class Ui_Listagem(object):
    def setupUi(self, Listagem):
        self.Listagem = Listagem  # Guarda a referência da janela
        Listagem.setObjectName("Listagem")
        Listagem.resize(967, 682)
        Listagem.setStyleSheet("background-color: #F1F1F1;")

        self.pushButton_listar = QtWidgets.QPushButton(Listagem)
        self.pushButton_listar.setGeometry(QtCore.QRect(40, 30, 141, 51))
        self.pushButton_listar.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_listar.setObjectName("pushButton_listar")
        self.pushButton_listar.clicked.connect(self.lista)

        self.pushButton_Sair = QtWidgets.QPushButton(Listagem)
        self.pushButton_Sair.setGeometry(QtCore.QRect(40, 560, 141, 51))
        self.pushButton_Sair.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.pushButton_Sair.setObjectName("pushButton_Sair")
        self.pushButton_Sair.clicked.connect(self.sair)

        self.tableWidget = QtWidgets.QTableWidget(Listagem)
        self.tableWidget.setGeometry(QtCore.QRect(200, 30, 721, 581))
        self.tableWidget.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(5)
        self.tableWidget.setRowCount(0)
        self.tableWidget.setHorizontalHeaderLabels(["Código", "Nome", "Tipo de comida", "Preço", "Serve", "Observação"])

        self.retranslateUi(Listagem)
        QtCore.QMetaObject.connectSlotsByName(Listagem)

    def retranslateUi(self, Listagem):
        _translate = QtCore.QCoreApplication.translate
        Listagem.setWindowTitle(_translate("Listagem", "Listagem"))
        self.pushButton_listar.setText(_translate("Listagem", "Listar"))
        self.pushButton_Sair.setText(_translate("Listagem", "Sair"))

    def lista(self):
        cursor.execute("SELECT * FROM pedidos") 
        resultados = cursor.fetchall()

        self.tableWidget.setRowCount(0)

        for i, linha in enumerate(resultados):
            self.tableWidget.insertRow(i)
            for j, valor in enumerate(linha):
                item = QtWidgets.QTableWidgetItem(str(valor))
                self.tableWidget.setItem(i, j, item)

    def sair(self):
        self.Listagem.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Listagem = QtWidgets.QWidget()
    ui = Ui_Listagem()
    ui.setupUi(Listagem)
    Listagem.show()
    sys.exit(app.exec_())
