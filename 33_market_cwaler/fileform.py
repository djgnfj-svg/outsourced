# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'fileform.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(293, 293)
        self.file_line1 = QLineEdit(Form)
        self.file_line1.setObjectName(u"file_line1")
        self.file_line1.setGeometry(QRect(30, 40, 131, 31))
        self.file_line1.setReadOnly(True)
        self.Btn_file1 = QPushButton(Form)
        self.Btn_file1.setObjectName(u"Btn_file1")
        self.Btn_file1.setGeometry(QRect(179, 40, 81, 31))
        self.Btn_result = QPushButton(Form)
        self.Btn_result.setObjectName(u"Btn_result")
        self.Btn_result.setGeometry(QRect(70, 160, 151, 91))
        self.file_line2 = QLineEdit(Form)
        self.file_line2.setObjectName(u"file_line2")
        self.file_line2.setGeometry(QRect(30, 110, 131, 31))
        self.file_line2.setReadOnly(True)
        self.Btn_file2 = QPushButton(Form)
        self.Btn_file2.setObjectName(u"Btn_file2")
        self.Btn_file2.setGeometry(QRect(180, 110, 81, 31))
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(30, 20, 56, 12))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(30, 90, 56, 12))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.Btn_file1.setText(QCoreApplication.translate("Form", u"\ud30c\uc77c\uc120\ud0dd", None))
        self.Btn_result.setText(QCoreApplication.translate("Form", u"\ucd9c\ub825", None))
        self.Btn_file2.setText(QCoreApplication.translate("Form", u"\ud30c\uc77c\uc120\ud0dd", None))
        self.label.setText(QCoreApplication.translate("Form", u"\ucd5c\uc2e0\ud30c\uc77c", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\ube44\uad50\ud30c\uc77c", None))
    # retranslateUi

