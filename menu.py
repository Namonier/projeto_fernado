from PyQt5 import QtCore, QtGui, QtWidgets
from cadastros import Ui_telacadastrar
from Lista import Ui_Listagem
from sobre import Ui_MainWindow


class Ui_Telamenu(object):
    def setupUi(self, Telamenu):
        Telamenu.setObjectName("Telamenu")
        Telamenu.resize(705, 550)
        Telamenu.setMinimumSize(QtCore.QSize(705, 550))
        Telamenu.setMaximumSize(QtCore.QSize(1287, 1100))
        Telamenu.setAutoFillBackground(False)
        Telamenu.setStyleSheet("background-color: FFFFFF;")
        self.centralwidget = QtWidgets.QWidget(Telamenu)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.left_container = QtWidgets.QFrame(self.centralwidget)
        self.left_container.setMaximumSize(QtCore.QSize(200, 16777215))
        self.left_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.left_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.left_container.setObjectName("left_container")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.left_container)
        self.verticalLayout.setObjectName("verticalLayout")
        self.frame = QtWidgets.QFrame(self.left_container)
        self.frame.setMinimumSize(QtCore.QSize(0, 50))
        self.frame.setMaximumSize(QtCore.QSize(16777215, 100))
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout_3.setContentsMargins(9, 0, 9, -1)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.label_nome_restaurante = QtWidgets.QLabel(self.frame)
        font = QtGui.QFont()
        font.setFamily("MS Shell Dlg 2")
        font.setPointSize(20)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(9)
        self.label_nome_restaurante.setFont(font)
        self.label_nome_restaurante.setStyleSheet("\n"
"font: 75 20pt \"MS Shell Dlg 2\";")
        self.label_nome_restaurante.setObjectName("label_nome_restaurante")
        self.verticalLayout_3.addWidget(self.label_nome_restaurante)
        self.verticalLayout.addWidget(self.frame)
        self.frame_leftbar = QtWidgets.QFrame(self.left_container)
        self.frame_leftbar.setStyleSheet("QPushButton {\n"
"    color: rgb(0,0,0);\n"
"    background-color: rgb(255,255,255);\n"
"    border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(205,205,205);\n"
"}\n"
"\n"
"\n"
"")
        self.frame_leftbar.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_leftbar.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_leftbar.setObjectName("frame_leftbar")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame_leftbar)
        self.verticalLayout_2.setContentsMargins(9, 9, 9, 0)
        self.verticalLayout_2.setSpacing(6)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.pushButton_cadastrar = QtWidgets.QPushButton(self.frame_leftbar)
        self.pushButton_cadastrar.setMinimumSize(QtCore.QSize(0, 30))
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.pushButton_cadastrar.setFont(font)
        self.pushButton_cadastrar.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.pushButton_cadastrar.setObjectName("pushButton_cadastrar")
        
        self.pushButton_cadastrar.clicked.connect(self.cadastro)
        
        self.verticalLayout_2.addWidget(self.pushButton_cadastrar)
        self.pushButton_listar = QtWidgets.QPushButton(self.frame_leftbar)
        self.pushButton_listar.setMinimumSize(QtCore.QSize(0, 30))
        
        self.pushButton_cadastrar.clicked.connect(self.cadastro)
        
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.pushButton_listar.setFont(font)
        self.pushButton_listar.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.pushButton_listar.setObjectName("pushButton_listar")
        self.verticalLayout_2.addWidget(self.pushButton_listar)
        self.pushButton_sobre = QtWidgets.QPushButton(self.frame_leftbar)
        self.pushButton_sobre.setMinimumSize(QtCore.QSize(0, 30))
        
        self.pushButton_listar.clicked.connect(self.listar)
        
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.pushButton_sobre.setFont(font)
        self.pushButton_sobre.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.pushButton_sobre.setStyleSheet("")
        self.pushButton_sobre.setObjectName("pushButton_sobre")
        self.verticalLayout_2.addWidget(self.pushButton_sobre)
        spacerItem = QtWidgets.QSpacerItem(20, 30, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_2.addItem(spacerItem)
        self.pushButton_sair = QtWidgets.QPushButton(self.frame_leftbar)
        self.pushButton_sair.setMinimumSize(QtCore.QSize(0, 30))
        
        self.pushButton_sobre.clicked.connect(self.sobre)
        
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.pushButton_sair.setFont(font)
        self.pushButton_sair.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.pushButton_sair.setObjectName("pushButton_sair")
        
        self.pushButton_sair.clicked.connect(self.sair)
        
        self.verticalLayout_2.addWidget(self.pushButton_sair)
        self.verticalLayout.addWidget(self.frame_leftbar)
        self.horizontalLayout.addWidget(self.left_container)
        self.main_container = QtWidgets.QFrame(self.centralwidget)
        self.main_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.main_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.main_container.setObjectName("main_container")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.main_container)
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.label_imagem_logo = QtWidgets.QLabel(self.main_container)
        self.label_imagem_logo.setText("")
        self.label_imagem_logo.setPixmap(QtGui.QPixmap("logo_principal.png"))
        self.label_imagem_logo.setScaledContents(True)
        self.label_imagem_logo.setObjectName("label_imagem_logo")
        self.verticalLayout_5.addWidget(self.label_imagem_logo)
        self.horizontalLayout.addWidget(self.main_container)
        Telamenu.setCentralWidget(self.centralwidget)

        self.retranslateUi(Telamenu)
        QtCore.QMetaObject.connectSlotsByName(Telamenu)

    def retranslateUi(self, Telamenu):
        _translate = QtCore.QCoreApplication.translate
        Telamenu.setWindowTitle(_translate("Telamenu", "Janela Principal"))
        self.label_nome_restaurante.setText(_translate("Telamenu", "<html><head/><body><p align=\"center\"><span style=\" font-size:12pt; font-weight:600; color:#ffffff;\">RESTAURANTE</span></p><p align=\"center\"><span style=\" font-size:12pt; font-weight:600; color:#ffffff;\">COMEU, MORREU</span></p></body></html>"))
        self.pushButton_cadastrar.setText(_translate("Telamenu", "CADASTRAR"))
        self.pushButton_listar.setText(_translate("Telamenu", "LISTAR"))
        self.pushButton_sobre.setText(_translate("Telamenu", "SOBRE"))
        self.pushButton_sair.setText(_translate("Telamenu", "SAIR"))
        
        
    def cadastro(self):    

            # criar uma tela vazia
            self.tela = QtWidgets.QMainWindow()
            # criar um objeto da tela que deseja exibir
            self.cad = Ui_telacadastrar()
            # associar a tela vazia com o código da tela a exibir
            self.cad.setupUi(self.tela)
            # exibir a nova tela
            self.tela.show()

            
    def listar(self):
            self.tela = QtWidgets.QMainWindow()
            self.cad = Ui_Listagem()
            self.cad.setupUi(self.tela)
            self.tela.show()
        
    
    def sobre(self):
            self.tela = QtWidgets.QMainWindow()
            self.cad = Ui_MainWindow()
            self.cad.setupUi(self.tela)
            self.tela.show()
            
    def sair(self):
        Telamenu.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Telamenu = QtWidgets.QMainWindow()
    ui = Ui_Telamenu()
    ui.setupUi(Telamenu)
    Telamenu.show()
    sys.exit(app.exec_())
