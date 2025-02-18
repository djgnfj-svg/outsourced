# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file '4st_uI.ui'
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
from PySide6.QtWidgets import (QApplication, QDateEdit, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QRadioButton, QSizePolicy, QStatusBar, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(791, 577)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gallery_label = QLabel(self.centralwidget)
        self.gallery_label.setObjectName(u"gallery_label")
        self.gallery_label.setGeometry(QRect(20, 30, 91, 31))
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(20, 80, 371, 41))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.maingallery_Radiobtn = QRadioButton(self.horizontalLayoutWidget)
        self.maingallery_Radiobtn.setObjectName(u"maingallery_Radiobtn")
        self.maingallery_Radiobtn.setChecked(True)

        self.horizontalLayout.addWidget(self.maingallery_Radiobtn)

        self.minorgallery_Radiobtn = QRadioButton(self.horizontalLayoutWidget)
        self.minorgallery_Radiobtn.setObjectName(u"minorgallery_Radiobtn")

        self.horizontalLayout.addWidget(self.minorgallery_Radiobtn)

        self.minigallery_Radiobtn = QRadioButton(self.horizontalLayoutWidget)
        self.minigallery_Radiobtn.setObjectName(u"minigallery_Radiobtn")

        self.horizontalLayout.addWidget(self.minigallery_Radiobtn)

        self.date_label = QLabel(self.centralwidget)
        self.date_label.setObjectName(u"date_label")
        self.date_label.setGeometry(QRect(420, 30, 71, 41))
        self.horizontalLayoutWidget_2 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(490, 80, 301, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.word_Radiobtn = QRadioButton(self.horizontalLayoutWidget_2)
        self.word_Radiobtn.setObjectName(u"word_Radiobtn")
        self.word_Radiobtn.setChecked(True)

        self.horizontalLayout_2.addWidget(self.word_Radiobtn)

        self.comment_Radiobtn = QRadioButton(self.horizontalLayoutWidget_2)
        self.comment_Radiobtn.setObjectName(u"comment_Radiobtn")

        self.horizontalLayout_2.addWidget(self.comment_Radiobtn)

        self.save_btn = QPushButton(self.centralwidget)
        self.save_btn.setObjectName(u"save_btn")
        self.save_btn.setGeometry(QRect(670, 500, 111, 51))
        self.gallery_btn = QPushButton(self.centralwidget)
        self.gallery_btn.setObjectName(u"gallery_btn")
        self.gallery_btn.setGeometry(QRect(290, 30, 91, 31))
        self.date_btn = QPushButton(self.centralwidget)
        self.date_btn.setObjectName(u"date_btn")
        self.date_btn.setGeometry(QRect(700, 30, 71, 41))
        self.date_input = QDateEdit(self.centralwidget)
        self.date_input.setObjectName(u"date_input")
        self.date_input.setGeometry(QRect(490, 30, 201, 41))
        self.date_input.setCalendarPopup(True)
        self.crawling_label = QLabel(self.centralwidget)
        self.crawling_label.setObjectName(u"crawling_label")
        self.crawling_label.setGeometry(QRect(420, 80, 61, 31))
        self.gallery_input = QLineEdit(self.centralwidget)
        self.gallery_input.setObjectName(u"gallery_input")
        self.gallery_input.setGeometry(QRect(110, 30, 171, 31))
        self.log_label = QLabel(self.centralwidget)
        self.log_label.setObjectName(u"log_label")
        self.log_label.setGeometry(QRect(20, 130, 751, 51))
        self.view_table = QTableWidget(self.centralwidget)
        self.view_table.setObjectName(u"view_table")
        self.view_table.setGeometry(QRect(10, 200, 771, 291))
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.gallery_label.setText(QCoreApplication.translate("MainWindow", u"\uac24\ub7ec\ub9ac ID \uc785\ub825", None))
        self.maingallery_Radiobtn.setText(QCoreApplication.translate("MainWindow", u"\uac24\ub7ec\ub9ac", None))
        self.minorgallery_Radiobtn.setText(QCoreApplication.translate("MainWindow", u"\ub9c8\uc774\ub108", None))
        self.minigallery_Radiobtn.setText(QCoreApplication.translate("MainWindow", u"\ubbf8\ub2c8", None))
        self.date_label.setText(QCoreApplication.translate("MainWindow", u"\ub0a0\uc9dc\uc785\ub825", None))
        self.word_Radiobtn.setText(QCoreApplication.translate("MainWindow", u"\uae00", None))
        self.comment_Radiobtn.setText(QCoreApplication.translate("MainWindow", u"\ub313\uae00", None))
        self.save_btn.setText(QCoreApplication.translate("MainWindow", u"csv\uc800\uc7a5", None))
        self.gallery_btn.setText(QCoreApplication.translate("MainWindow", u"\uac24\ub7ec\ub9ac\uac80\uc0c9", None))
        self.date_btn.setText(QCoreApplication.translate("MainWindow", u"\uac80\uc0c9", None))
        self.date_input.setDisplayFormat(QCoreApplication.translate("MainWindow", u"yyyy-MM-dd", None))
        self.crawling_label.setText(QCoreApplication.translate("MainWindow", u"\ud06c\ub864\ub9c1\uc885\ub958", None))
        self.log_label.setText("")
    # retranslateUi

