# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormCadastroprodVRRCtF.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_FormCadastroProd(object):
    def setupUi(self, FormCadastroProd):
        if not FormCadastroProd.objectName():
            FormCadastroProd.setObjectName(u"FormCadastroProd")
        FormCadastroProd.resize(595, 734)
        self.labelCadastroprod = QLabel(FormCadastroProd)
        self.labelCadastroprod.setObjectName(u"labelCadastroprod")
        self.labelCadastroprod.setGeometry(QRect(0, 20, 531, 16))
        font = QFont()
        font.setFamilies([u"Tempus Sans ITC"])
        font.setPointSize(16)
        self.labelCadastroprod.setFont(font)
        self.labelCadastroprod.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frameCadastroprod = QFrame(FormCadastroProd)
        self.frameCadastroprod.setObjectName(u"frameCadastroprod")
        self.frameCadastroprod.setGeometry(QRect(0, 50, 541, 241))
        self.frameCadastroprod.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameCadastroprod.setFrameShadow(QFrame.Shadow.Raised)
        self.pushButtonGravar = QPushButton(self.frameCadastroprod)
        self.pushButtonGravar.setObjectName(u"pushButtonGravar")
        self.pushButtonGravar.setGeometry(QRect(170, 190, 141, 24))
        self.pushButtonGravar.setFont(font)
        self.label_categoria = QLabel(self.frameCadastroprod)
        self.label_categoria.setObjectName(u"label_categoria")
        self.label_categoria.setGeometry(QRect(0, 70, 531, 31))
        self.label_categoria.setFont(font)
        self.label_categoria.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.comboBoxCategoria = QComboBox(self.frameCadastroprod)
        self.comboBoxCategoria.setObjectName(u"comboBoxCategoria")
        self.comboBoxCategoria.setGeometry(QRect(90, 70, 141, 24))
        self.lineEditNome = QLineEdit(self.frameCadastroprod)
        self.lineEditNome.setObjectName(u"lineEditNome")
        self.lineEditNome.setGeometry(QRect(70, 10, 311, 22))
        self.label_Valor = QLabel(self.frameCadastroprod)
        self.label_Valor.setObjectName(u"label_Valor")
        self.label_Valor.setGeometry(QRect(0, 130, 531, 16))
        self.label_Valor.setFont(font)
        self.label_Valor.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_valor = QLineEdit(self.frameCadastroprod)
        self.lineEdit_valor.setObjectName(u"lineEdit_valor")
        self.lineEdit_valor.setGeometry(QRect(60, 130, 171, 22))
        self.label_Nome = QLabel(self.frameCadastroprod)
        self.label_Nome.setObjectName(u"label_Nome")
        self.label_Nome.setGeometry(QRect(0, 10, 531, 16))
        self.label_Nome.setFont(font)
        self.label_Nome.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.tableWidget = QTableWidget(FormCadastroProd)
        if (self.tableWidget.columnCount() < 3):
            self.tableWidget.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(0, 320, 531, 401))

        self.retranslateUi(FormCadastroProd)

        QMetaObject.connectSlotsByName(FormCadastroProd)
    # setupUi

    def retranslateUi(self, FormCadastroProd):
        FormCadastroProd.setWindowTitle(QCoreApplication.translate("FormCadastroProd", u"Form", None))
        self.labelCadastroprod.setText(QCoreApplication.translate("FormCadastroProd", u"Cadastro de Produto", None))
        self.pushButtonGravar.setText(QCoreApplication.translate("FormCadastroProd", u"Gravar", None))
        self.label_categoria.setText(QCoreApplication.translate("FormCadastroProd", u"Categoria", None))
        self.label_Valor.setText(QCoreApplication.translate("FormCadastroProd", u"Valor", None))
        self.label_Nome.setText(QCoreApplication.translate("FormCadastroProd", u"Nome", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormCadastroProd", u"Nome ", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormCadastroProd", u"Categoria", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormCadastroProd", u"Valor", None));
    # retranslateUi

