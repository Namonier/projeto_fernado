from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMessageBox

import mariadb
conexao = mariadb.connect(host="localhost", user="root", password="", database="restaurante")
cursor = conexao.cursor()


class Ui_telacadastrar(object):
    def setupUi(self, telacadastrar):
        telacadastrar.setObjectName("telacadastrar")
        telacadastrar.setEnabled(True)
        telacadastrar.resize(789, 550)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(telacadastrar.sizePolicy().hasHeightForWidth())
        telacadastrar.setSizePolicy(sizePolicy)
        telacadastrar.setMinimumSize(QtCore.QSize(705, 550))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("./prato.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        telacadastrar.setWindowIcon(icon)
        telacadastrar.setStyleSheet("background-color: ;")
        self.centralwidget = QtWidgets.QWidget(telacadastrar)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setContentsMargins(-1, -1, 10, -1)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName("verticalLayout")
        self.label_7 = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setBold(True)
        font.setItalic(True)
        font.setUnderline(True)
        font.setWeight(75)
        font.setStrikeOut(False)
        self.label_7.setFont(font)
        self.label_7.setObjectName("label_7")
        self.verticalLayout.addWidget(self.label_7)
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setStyleSheet("")
        self.label_2.setObjectName("label_2")
        self.verticalLayout.addWidget(self.label_2)
        self.lineEdit_nome = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_nome.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_nome.setObjectName("lineEdit_nome")
        self.verticalLayout.addWidget(self.lineEdit_nome)
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setStyleSheet("")
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label)
        self.comboBox_tipo = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox_tipo.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.comboBox_tipo.setObjectName("comboBox_tipo")
        self.comboBox_tipo.addItem("")
        self.comboBox_tipo.setItemText(0, "ITALIANA")
        self.comboBox_tipo.addItem("")
        self.comboBox_tipo.addItem("")
        self.comboBox_tipo.addItem("")
        self.verticalLayout.addWidget(self.comboBox_tipo)
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setStyleSheet("")
        self.label_3.setObjectName("label_3")
        self.verticalLayout.addWidget(self.label_3)
        self.lineEdit_preco = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_preco.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_preco.setObjectName("lineEdit_preco")
        self.verticalLayout.addWidget(self.lineEdit_preco)
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setStyleSheet("")
        self.label_4.setObjectName("label_4")
        self.verticalLayout.addWidget(self.label_4)
        self.groupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox.setTitle("")
        self.groupBox.setObjectName("groupBox")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.groupBox)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.radioButton_umapessoa = QtWidgets.QRadioButton(self.groupBox)
        self.radioButton_umapessoa.setObjectName("radioButton_umapessoa")
        self.verticalLayout_2.addWidget(self.radioButton_umapessoa)
        self.radioButton_duaspessoas = QtWidgets.QRadioButton(self.groupBox)
        self.radioButton_duaspessoas.setObjectName("radioButton_duaspessoas")
        self.verticalLayout_2.addWidget(self.radioButton_duaspessoas)
        self.radioButton_quatropessoas = QtWidgets.QRadioButton(self.groupBox)
        self.radioButton_quatropessoas.setObjectName("radioButton_quatropessoas")
        self.verticalLayout_2.addWidget(self.radioButton_quatropessoas)
        self.radioButton_oitopessoas = QtWidgets.QRadioButton(self.groupBox)
        self.radioButton_oitopessoas.setObjectName("radioButton_oitopessoas")
        self.verticalLayout_2.addWidget(self.radioButton_oitopessoas)
        self.verticalLayout.addWidget(self.groupBox)
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setObjectName("label_5")
        self.verticalLayout.addWidget(self.label_5)
        self.plainTextEdit_observacao = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.plainTextEdit_observacao.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.plainTextEdit_observacao.setObjectName("plainTextEdit_observacao")
        self.verticalLayout.addWidget(self.plainTextEdit_observacao)
        self.pushButton_salvar = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_salvar.setStyleSheet("background-color: rgb(255, 85, 0);")
        self.pushButton_salvar.setObjectName("pushButton_salvar")
        
        self.pushButton_salvar.clicked.connect(self.salvar)

        self.verticalLayout.addWidget(self.pushButton_salvar)
        self.horizontalLayout_3.addLayout(self.verticalLayout)
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setEnabled(True)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_6.sizePolicy().hasHeightForWidth())
        self.label_6.setSizePolicy(sizePolicy)
        self.label_6.setText("")
        self.label_6.setPixmap(QtGui.QPixmap("logo_principal.png"))
        self.label_6.setScaledContents(True)
        self.label_6.setObjectName("label_6")
        self.horizontalLayout_3.addWidget(self.label_6)
        telacadastrar.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(telacadastrar)
        self.statusbar.setObjectName("statusbar")
        telacadastrar.setStatusBar(self.statusbar)

        self.retranslateUi(telacadastrar)
        QtCore.QMetaObject.connectSlotsByName(telacadastrar)

    def retranslateUi(self, telacadastrar):
        _translate = QtCore.QCoreApplication.translate
        telacadastrar.setWindowTitle(_translate("telacadastrar", "CADASTRO"))
        self.label_7.setText(_translate("telacadastrar", "COMEU MORREU RESTAURANTE"))
        self.label_2.setText(_translate("telacadastrar", "NOME DO PRATO:"))
        self.label.setText(_translate("telacadastrar", "TIPO DE COMIDA:"))
        self.comboBox_tipo.setItemText(1, _translate("telacadastrar", "JAPONESA"))
        self.comboBox_tipo.setItemText(2, _translate("telacadastrar", "AMERICANA"))
        self.comboBox_tipo.setItemText(3, _translate("telacadastrar", "NORDESTINA"))
        self.label_3.setText(_translate("telacadastrar", "PREÇO: "))
        self.label_4.setText(_translate("telacadastrar", "SERVE:"))
        self.radioButton_umapessoa.setText(_translate("telacadastrar", "1 PESSOA"))
        self.radioButton_duaspessoas.setText(_translate("telacadastrar", "2 PESSOAS"))
        self.radioButton_quatropessoas.setText(_translate("telacadastrar", "4 PESSOAS"))
        self.radioButton_oitopessoas.setText(_translate("telacadastrar", "8 PESSOAS"))
        self.label_5.setText(_translate("telacadastrar", "OBSERVAÇÃO: "))
        self.pushButton_salvar.setText(_translate("telacadastrar", "SALVAR"))
        

    def salvar(self):
        nome = self.lineEdit_nome.text()
        tipo = self.comboBox_tipo.currentText()
        preco = self.lineEdit_preco.text()
        quantidade = "Indefinido"
        
        if self.radioButton_umapessoa.isChecked():
            quantidade = "1 pessoa"
        elif self.radioButton_duaspessoas.isChecked():
            quantidade = "2 pessoas"
        elif self.radioButton_quatropessoas.isChecked():
            quantidade = "4 pessoas"
        elif self.radioButton_oitopessoas.isChecked():
            quantidade = "8 pessoas"
            
        obs = self.plainTextEdit_observacao.toPlainText()    

        sql = f'''INSERT INTO pedidos VALUES(null,'{nome}', '{tipo}', '{preco}', '{quantidade}', '{obs}') '''
        
        cursor.execute(sql)
        conexao.commit()
        
        print(nome, tipo, preco, quantidade, obs)
                
        #print("GRAVADO COM SUCESSO.")
        
        msg = QMessageBox()
        msg.setWindowTitle("Aviso")
        msg.setText("Gravado com Sucesso!")
        msg.exec()
        
        self.lineEdit_nome.setText('')
        self.lineEdit_preco.setText('')
        self.radioButton_umapessoa.isChecked()
        self.plainTextEdit_observacao.setText('')
        
        
        
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    telacadastrar = QtWidgets.QMainWindow()
    ui = Ui_telacadastrar()
    ui.setupUi(telacadastrar)
    telacadastrar.show()
    sys.exit(app.exec_())
