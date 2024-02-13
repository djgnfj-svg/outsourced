# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file '11base.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHeaderView, QLabel,
    QMainWindow, QPlainTextEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QTextEdit, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(782, 607)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.url_btn = QPushButton(self.centralwidget)
        self.url_btn.setObjectName(u"url_btn")
        self.url_btn.setGeometry(QRect(660, 20, 111, 61))
        self.url_btn.setContextMenuPolicy(Qt.DefaultContextMenu)
        self.url_btn.setLayoutDirection(Qt.LeftToRight)
        self.url_textedit = QPlainTextEdit(self.centralwidget)
        self.url_textedit.setObjectName(u"url_textedit")
        self.url_textedit.setGeometry(QRect(100, 20, 451, 61))
        font = QFont()
        font.setFamilies([u"\uad74\ub9bc"])
        font.setPointSize(11)
        self.url_textedit.setFont(font)
        self.log_textedit = QTextEdit(self.centralwidget)
        self.log_textedit.setObjectName(u"log_textedit")
        self.log_textedit.setGeometry(QRect(10, 360, 621, 221))
        self.log_textedit.setReadOnly(True)
        self.excel_save_btn = QPushButton(self.centralwidget)
        self.excel_save_btn.setObjectName(u"excel_save_btn")
        self.excel_save_btn.setGeometry(QRect(650, 420, 121, 111))
        font1 = QFont()
        font1.setFamilies([u"\uad74\ub9bc"])
        font1.setPointSize(14)
        self.excel_save_btn.setFont(font1)
        self.excel_save_btn.setContextMenuPolicy(Qt.DefaultContextMenu)
        self.excel_save_btn.setLayoutDirection(Qt.RightToLeft)
        self.filename_label = QLabel(self.centralwidget)
        self.filename_label.setObjectName(u"filename_label")
        self.filename_label.setGeometry(QRect(650, 360, 121, 21))
        self.filename_label.setFont(font)
        self.filename_label.setMouseTracking(False)
        self.filename_label.setLayoutDirection(Qt.LeftToRight)
        self.filename_label.setAlignment(Qt.AlignCenter)
        self.file_textedit = QPlainTextEdit(self.centralwidget)
        self.file_textedit.setObjectName(u"file_textedit")
        self.file_textedit.setGeometry(QRect(650, 380, 121, 31))
        self.target_combox = QComboBox(self.centralwidget)
        self.target_combox.addItem("")
        icon = QIcon()
        icon.addFile(u"assets/instagram.png", QSize(), QIcon.Normal, QIcon.Off)
        self.target_combox.addItem(icon, "")
        icon1 = QIcon()
        icon1.addFile(u"assets/facebook.png", QSize(), QIcon.Normal, QIcon.Off)
        self.target_combox.addItem(icon1, "")
        icon2 = QIcon()
        icon2.addFile(u"assets/naver_blog.png", QSize(), QIcon.Normal, QIcon.Off)
        self.target_combox.addItem(icon2, "")
        icon3 = QIcon()
        icon3.addFile(u"assets/youtube.png", QSize(), QIcon.Normal, QIcon.Off)
        self.target_combox.addItem(icon3, "")
        self.target_combox.setObjectName(u"target_combox")
        self.target_combox.setGeometry(QRect(10, 20, 81, 61))
        font2 = QFont()
        font2.setFamilies([u"\uad74\ub9bc"])
        font2.setPointSize(12)
        self.target_combox.setFont(font2)
        self.target_combox.setLayoutDirection(Qt.LeftToRight)
        self.target_combox.setEditable(False)
        self.target_combox.setIconSize(QSize(48, 48))
        self.target_combox.setDuplicatesEnabled(False)
        self.log_tableview = QTableWidget(self.centralwidget)
        self.log_tableview.setObjectName(u"log_tableview")
        self.log_tableview.setGeometry(QRect(10, 100, 761, 241))
        self.log_tableview.setRowCount(0)
        self.log_tableview.setColumnCount(0)
        self.log_tableview.horizontalHeader().setCascadingSectionResizes(False)
        self.log_tableview.horizontalHeader().setProperty("showSortIndicator", False)
        self.log_tableview.horizontalHeader().setStretchLastSection(True)
        self.log_tableview.verticalHeader().setVisible(False)
        self.log_tableview.verticalHeader().setCascadingSectionResizes(False)
        self.log_tableview.verticalHeader().setProperty("showSortIndicator", False)
        self.log_tableview.verticalHeader().setStretchLastSection(False)
        self.year_combo = QComboBox(self.centralwidget)
        self.year_combo.addItem("")
        self.year_combo.addItem("")
        self.year_combo.addItem("")
        self.year_combo.addItem("")
        self.year_combo.addItem("")
        self.year_combo.addItem("")
        self.year_combo.addItem("")
        self.year_combo.setObjectName(u"year_combo")
        self.year_combo.setGeometry(QRect(570, 60, 76, 22))
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(570, 30, 81, 21))
        self.label.setFont(font2)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.url_btn.setText(QCoreApplication.translate("MainWindow", u"URL \uac80\uc0c9", None))
        self.url_textedit.setPlainText("")
        self.excel_save_btn.setText(QCoreApplication.translate("MainWindow", u"\uc5d1\uc140\uc800\uc7a5", None))
        self.filename_label.setText(QCoreApplication.translate("MainWindow", u"\ud30c\uc77c\uba85(xlsx \uc81c\uc678)", None))
        self.target_combox.setItemText(0, QCoreApplication.translate("MainWindow", u"\uae30\ubcf8", None))
        self.target_combox.setItemText(1, "")
        self.target_combox.setItemText(2, "")
        self.target_combox.setItemText(3, "")
        self.target_combox.setItemText(4, "")

        self.year_combo.setItemText(0, QCoreApplication.translate("MainWindow", u"2024", None))
        self.year_combo.setItemText(1, QCoreApplication.translate("MainWindow", u"2023", None))
        self.year_combo.setItemText(2, QCoreApplication.translate("MainWindow", u"2022", None))
        self.year_combo.setItemText(3, QCoreApplication.translate("MainWindow", u"2021", None))
        self.year_combo.setItemText(4, QCoreApplication.translate("MainWindow", u"2020", None))
        self.year_combo.setItemText(5, QCoreApplication.translate("MainWindow", u"2019", None))
        self.year_combo.setItemText(6, QCoreApplication.translate("MainWindow", u"2018", None))

        self.label.setText(QCoreApplication.translate("MainWindow", u"\ub144\ub3c4\uc120\ud0dd", None))
    # retranslateUi

