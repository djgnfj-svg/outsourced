# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
##
## Created by: Qt User Interface Compiler version 6.6.1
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QMainWindow,
    QPushButton, QSizePolicy, QTextBrowser, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setWindowModality(Qt.WindowModal)
        MainWindow.resize(562, 438)
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setStyleSheet(u"QPushButton {\n"
"	font: 14pt \"Franklin Gothic Medium\";\n"
"	color: white;\n"
"	background-color: rgb(58, 134, 255);\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"	background-color: rgb(85, 170, 255); /* Lighter shade for hover */\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"	background-color: rgb(25, 100, 255); /* Darker shade for pressed */\n"
"}\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy1)
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 30, 541, 71))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.getkeyword_btn = QPushButton(self.horizontalLayoutWidget)
        self.getkeyword_btn.setObjectName(u"getkeyword_btn")
        self.getkeyword_btn.setMaximumSize(QSize(130, 50))
        self.getkeyword_btn.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.getkeyword_btn)

        self.ai_write_btn = QPushButton(self.horizontalLayoutWidget)
        self.ai_write_btn.setObjectName(u"ai_write_btn")
        self.ai_write_btn.setMaximumSize(QSize(130, 50))

        self.horizontalLayout.addWidget(self.ai_write_btn)

        self.upload_btn = QPushButton(self.horizontalLayoutWidget)
        self.upload_btn.setObjectName(u"upload_btn")
        self.upload_btn.setMaximumSize(QSize(130, 50))

        self.horizontalLayout.addWidget(self.upload_btn)

        self.setting_btn = QPushButton(self.horizontalLayoutWidget)
        self.setting_btn.setObjectName(u"setting_btn")
        self.setting_btn.setMaximumSize(QSize(130, 50))

        self.horizontalLayout.addWidget(self.setting_btn)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(10, 130, 541, 291))
        self.text_log = QTextBrowser(self.groupBox)
        self.text_log.setObjectName(u"text_log")
        self.text_log.setGeometry(QRect(10, 20, 521, 261))
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.getkeyword_btn.setText(QCoreApplication.translate("MainWindow", u"\ud0a4\uc6cc\ub4dc\uac00\uc838\uc624\uae30", None))
        self.ai_write_btn.setText(QCoreApplication.translate("MainWindow", u"AI\uae00\uc4f0\uae30", None))
        self.upload_btn.setText(QCoreApplication.translate("MainWindow", u"\uc5c5\ub85c\ub4dc", None))
        self.setting_btn.setText(QCoreApplication.translate("MainWindow", u"\uc124\uc815", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"LOG", None))
    # retranslateUi

