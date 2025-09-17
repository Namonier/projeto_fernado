from PyQt5 import QtCore, QtGui, QtWidgets
from menu import Ui_Telamenu

import mariadb
conexao = mariadb.connect(host="localhost", user="root", password="", database="restaurante")
cursor = conexao.cursor()

class Ui_Telalogin(object):
    def setupUi(self, Telalogin):
        Telalogin.setObjectName("Telalogin")
        Telalogin.resize(644, 418)
        Telalogin.setMinimumSize(QtCore.QSize(400, 400))
        Telalogin.setMaximumSize(QtCore.QSize(644, 418))
        Telalogin.setStyleSheet("background-color: FFFFFF;")
        self.centralwidget = QtWidgets.QWidget(Telalogin)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.frame = QtWidgets.QFrame(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Maximum, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy)
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.frame_3 = QtWidgets.QFrame(self.frame)
        self.frame_3.setMinimumSize(QtCore.QSize(200, 0))
        self.frame_3.setMaximumSize(QtCore.QSize(100, 16777215))
        self.frame_3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_3.setObjectName("frame_3")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.frame_3)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.label = QtWidgets.QLabel(self.frame_3)
        self.label.setObjectName("label")
        self.verticalLayout_4.addWidget(self.label)
        self.label_2 = QtWidgets.QLabel(self.frame_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy)
        self.label_2.setObjectName("label_2")
        self.verticalLayout_4.addWidget(self.label_2)
        self.lineEdit_login = QtWidgets.QLineEdit(self.frame_3)
        self.lineEdit_login.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_login.setObjectName("lineEdit_login")
        self.verticalLayout_4.addWidget(self.lineEdit_login)
        self.label_3 = QtWidgets.QLabel(self.frame_3)
        self.label_3.setObjectName("label_3")
        self.verticalLayout_4.addWidget(self.label_3)
        self.lineEdit_senha = QtWidgets.QLineEdit(self.frame_3)
        self.lineEdit_senha.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.lineEdit_senha.setText("")
        self.lineEdit_senha.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit_senha.setObjectName("lineEdit_senha")
        self.verticalLayout_4.addWidget(self.lineEdit_senha)
        self.verticalLayout_2.addWidget(self.frame_3)
        self.pushButton_entrar = QtWidgets.QPushButton(self.frame)
        self.pushButton_entrar.setMinimumSize(QtCore.QSize(100, 30))
        
        self.pushButton_entrar.clicked.connect(self.entrar)
        
        self.pushButton_entrar.setStyleSheet("QPushButton {\n"
"    color: rgb(0,0,0);\n"
"    background-color: rgb(255,255,255);\n"
"    border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(205,205,205);\n"
"}\n"
"")
        self.pushButton_entrar.setObjectName("pushButton_entrar")
        self.verticalLayout_2.addWidget(self.pushButton_entrar, 0, QtCore.Qt.AlignHCenter)
        self.horizontalLayout.addWidget(self.frame)
        self.frame_2 = QtWidgets.QFrame(self.centralwidget)
        self.frame_2.setMinimumSize(QtCore.QSize(400, 400))
        self.frame_2.setMaximumSize(QtCore.QSize(400, 400))
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_2.setObjectName("frame_2")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frame_2)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.label_4 = QtWidgets.QLabel(self.frame_2)
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap("cadeado_branco.jpg"))
        self.label_4.setScaledContents(True)
        self.label_4.setObjectName("label_4")
        self.verticalLayout_3.addWidget(self.label_4)
        self.horizontalLayout.addWidget(self.frame_2)
        Telalogin.setCentralWidget(self.centralwidget)

        self.retranslateUi(Telalogin)
        QtCore.QMetaObject.connectSlotsByName(Telalogin)

    def retranslateUi(self, Telalogin):
        _translate = QtCore.QCoreApplication.translate
        Telalogin.setWindowTitle(_translate("Telalogin", "LOGIN"))
        self.label.setText(_translate("Telalogin", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:8pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-weight:600; font-style:italic; color:#ffffff;\">   Restaurante</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:11pt; font-weight:600; font-style:italic; color:#ffffff;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-weight:600; font-style:italic; color:#ffffff;\">COMEU, MORREU</span></p></body></html>"))
        self.label_2.setText(_translate("Telalogin", "<html><head/><body><p><span style=\" font-weight:600; color:#ffffff;\">LOGIN</span></p></body></html>"))
        self.lineEdit_login.setPlaceholderText(_translate("Telalogin", "Digite seu usuário"))
        self.label_3.setText(_translate("Telalogin", "<html><head/><body><p><span style=\" font-weight:600; color:#ffffff;\">SENHA</span></p></body></html>"))
        self.lineEdit_senha.setPlaceholderText(_translate("Telalogin", "Digite sua senha"))
        self.pushButton_entrar.setText(_translate("Telalogin", "Entrar"))
        
        
    def entrar(self):
        login = self.lineEdit_login.text()
        senha = self.lineEdit_senha.text()
        
        sql = f"SELECT * FROM usuario WHERE nome = '{login}' and senha = md5('{senha}');"
        
        cursor.execute(sql)
        
        if cursor.rowcount == 0:
            from PyQt5.QtWidgets import QMessageBox
            msg = QMessageBox()
            msg.setText("USUÁRIO OU SENHA INCORRETOS")
            msg.exec_()
            self.lineEdit_senha.setText("")
            
            return
        else:
            print('ACESSO PERMITIDO.')

            # criar uma tela vazia
            self.tela = QtWidgets.QMainWindow()
            # criar um objeto da tela que deseja exibir
            self.menu = Ui_Telamenu()
            # associar a tela vazia com o código da tela a exibir
            self.menu.setupUi(self.tela)
            # exibir a nova tela
            self.tela.show()

            self.lineEdit_login.setText("")
            self.lineEdit_senha.setText("")
            

            




if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Telalogin = QtWidgets.QMainWindow()
    ui = Ui_Telalogin()
    ui.setupUi(Telalogin)
    Telalogin.show()
    sys.exit(app.exec_())
