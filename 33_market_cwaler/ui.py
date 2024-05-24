# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui.ui'
##
## Created by: Qt User Interface Compiler version 6.7.0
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QGroupBox,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 599)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.Btn_Start = QPushButton(self.centralwidget)
        self.Btn_Start.setObjectName(u"Btn_Start")
        self.Btn_Start.setGeometry(QRect(320, 490, 121, 61))
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(20, 20, 271, 381))
        self.gridLayoutWidget = QWidget(self.groupBox)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(0, 20, 271, 361))
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.checkBox_Musinsa = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Musinsa.setObjectName(u"checkBox_Musinsa")

        self.gridLayout.addWidget(self.checkBox_Musinsa, 1, 1, 1, 1)

        self.checkBox_Kasina = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Kasina.setObjectName(u"checkBox_Kasina")

        self.gridLayout.addWidget(self.checkBox_Kasina, 3, 0, 1, 1)

        self.checkBox_Lotte = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Lotte.setObjectName(u"checkBox_Lotte")

        self.gridLayout.addWidget(self.checkBox_Lotte, 4, 0, 1, 1)

        self.checkBox_Okmall = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Okmall.setObjectName(u"checkBox_Okmall")

        self.gridLayout.addWidget(self.checkBox_Okmall, 2, 1, 1, 1)

        self.checkBox_Folder = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Folder.setObjectName(u"checkBox_Folder")

        self.gridLayout.addWidget(self.checkBox_Folder, 2, 0, 1, 1)

        self.checkBox_Onderfark = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Onderfark.setObjectName(u"checkBox_Onderfark")

        self.gridLayout.addWidget(self.checkBox_Onderfark, 3, 1, 1, 1)

        self.checkBox_ABC = QCheckBox(self.gridLayoutWidget)
        self.checkBox_ABC.setObjectName(u"checkBox_ABC")

        self.gridLayout.addWidget(self.checkBox_ABC, 1, 0, 1, 1)

        self.checkBox_SSG = QCheckBox(self.gridLayoutWidget)
        self.checkBox_SSG.setObjectName(u"checkBox_SSG")

        self.gridLayout.addWidget(self.checkBox_SSG, 4, 1, 1, 1)

        self.checkBox_All = QCheckBox(self.gridLayoutWidget)
        self.checkBox_All.setObjectName(u"checkBox_All")

        self.gridLayout.addWidget(self.checkBox_All, 0, 0, 1, 1)

        self.checkBox_Nike = QCheckBox(self.gridLayoutWidget)
        self.checkBox_Nike.setObjectName(u"checkBox_Nike")

        self.gridLayout.addWidget(self.checkBox_Nike, 1, 2, 1, 1)

        self.Btn_linkfile = QPushButton(self.centralwidget)
        self.Btn_linkfile.setObjectName(u"Btn_linkfile")
        self.Btn_linkfile.setGeometry(QRect(560, 360, 131, 51))
        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(490, 320, 291, 31))
        self.lineEdit.setReadOnly(True)
        self.Btn_Dilei = QPushButton(self.centralwidget)
        self.Btn_Dilei.setObjectName(u"Btn_Dilei")
        self.Btn_Dilei.setGeometry(QRect(500, 40, 121, 61))
        self.Btn_comparison = QPushButton(self.centralwidget)
        self.Btn_comparison.setObjectName(u"Btn_comparison")
        self.Btn_comparison.setGeometry(QRect(650, 40, 121, 61))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.Btn_Start.setText(QCoreApplication.translate("MainWindow", u"\uc2dc\uc791", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"GroupBox", None))
        self.checkBox_Musinsa.setText(QCoreApplication.translate("MainWindow", u"\ubb34\uc2e0\uc0ac", None))
        self.checkBox_Kasina.setText(QCoreApplication.translate("MainWindow", u"\uce74\uc2dc\ub098", None))
        self.checkBox_Lotte.setText(QCoreApplication.translate("MainWindow", u"\ub86f\ub370\uc628", None))
        self.checkBox_Okmall.setText(QCoreApplication.translate("MainWindow", u"\uc624\ucf00\uc774\ubab0", None))
        self.checkBox_Folder.setText(QCoreApplication.translate("MainWindow", u"\ud3f4\ub354", None))
        self.checkBox_Onderfark.setText(QCoreApplication.translate("MainWindow", u"\uc628 \ub354 \ud30c\ud06c", None))
        self.checkBox_ABC.setText(QCoreApplication.translate("MainWindow", u"ABC\ub9c8\ud2b8", None))
        self.checkBox_SSG.setText(QCoreApplication.translate("MainWindow", u"SSG", None))
        self.checkBox_All.setText(QCoreApplication.translate("MainWindow", u"\uc804\uccb4", None))
        self.checkBox_Nike.setText(QCoreApplication.translate("MainWindow", u"\ub098\uc774\ud0a4", None))
        self.Btn_linkfile.setText(QCoreApplication.translate("MainWindow", u"\ud30c\uc77c\uc120\ud0dd", None))
        self.Btn_Dilei.setText(QCoreApplication.translate("MainWindow", u"\ub51c\ub808\uc774 \uc124\uc815", None))
        self.Btn_comparison.setText(QCoreApplication.translate("MainWindow", u"\ud30c\uc77c\ube44\uad50", None))
    # retranslateUi

