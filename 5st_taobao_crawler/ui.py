# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file '5st_ui.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(900, 723)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.search_btn = QPushButton(self.centralwidget)
        self.search_btn.setObjectName(u"search_btn")
        self.search_btn.setGeometry(QRect(620, 630, 131, 61))
        self.seller_label = QLabel(self.centralwidget)
        self.seller_label.setObjectName(u"seller_label")
        self.seller_label.setGeometry(QRect(50, 110, 81, 20))
        self.name_label = QLabel(self.centralwidget)
        self.name_label.setObjectName(u"name_label")
        self.name_label.setGeometry(QRect(50, 60, 56, 12))
        self.time_label = QLabel(self.centralwidget)
        self.time_label.setObjectName(u"time_label")
        self.time_label.setGeometry(QRect(350, 100, 56, 31))
        self.just_text = QLabel(self.centralwidget)
        self.just_text.setObjectName(u"just_text")
        self.just_text.setGeometry(QRect(630, 110, 16, 16))
        font = QFont()
        font.setPointSize(13)
        self.just_text.setFont(font)
        self.excel_save_btn = QPushButton(self.centralwidget)
        self.excel_save_btn.setObjectName(u"excel_save_btn")
        self.excel_save_btn.setGeometry(QRect(760, 630, 131, 61))
        self.startdate = QDateEdit(self.centralwidget)
        self.startdate.setObjectName(u"startdate")
        self.startdate.setGeometry(QRect(420, 110, 191, 21))
        self.startdate.setCalendarPopup(True)
        self.enddate = QDateEdit(self.centralwidget)
        self.enddate.setObjectName(u"enddate")
        self.enddate.setGeometry(QRect(650, 110, 191, 21))
        self.enddate.setCalendarPopup(True)
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 160, 881, 80))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_4)

        self.order_type_label = QLabel(self.horizontalLayoutWidget)
        self.order_type_label.setObjectName(u"order_type_label")

        self.horizontalLayout.addWidget(self.order_type_label)

        self.order_type_comboBox = QComboBox(self.horizontalLayoutWidget)
        self.order_type_comboBox.setObjectName(u"order_type_comboBox")

        self.horizontalLayout.addWidget(self.order_type_comboBox)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.Trans_status_label = QLabel(self.horizontalLayoutWidget)
        self.Trans_status_label.setObjectName(u"Trans_status_label")

        self.horizontalLayout.addWidget(self.Trans_status_label)

        self.Trans_status_comboBox = QComboBox(self.horizontalLayoutWidget)
        self.Trans_status_comboBox.setObjectName(u"Trans_status_comboBox")

        self.horizontalLayout.addWidget(self.Trans_status_comboBox)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.review_status_label = QLabel(self.horizontalLayoutWidget)
        self.review_status_label.setObjectName(u"review_status_label")

        self.horizontalLayout.addWidget(self.review_status_label)

        self.review_status_comboBox = QComboBox(self.horizontalLayoutWidget)
        self.review_status_comboBox.setObjectName(u"review_status_comboBox")

        self.horizontalLayout.addWidget(self.review_status_comboBox)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.after_sale_service_label = QLabel(self.horizontalLayoutWidget)
        self.after_sale_service_label.setObjectName(u"after_sale_service_label")

        self.horizontalLayout.addWidget(self.after_sale_service_label)

        self.after_sale_service_comboBox = QComboBox(self.horizontalLayoutWidget)
        self.after_sale_service_comboBox.setObjectName(u"after_sale_service_comboBox")

        self.horizontalLayout.addWidget(self.after_sale_service_comboBox)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_5)

        self.name_input = QLineEdit(self.centralwidget)
        self.name_input.setObjectName(u"name_input")
        self.name_input.setGeometry(QRect(150, 50, 691, 31))
        self.seller_input = QLineEdit(self.centralwidget)
        self.seller_input.setObjectName(u"seller_input")
        self.seller_input.setGeometry(QRect(150, 100, 181, 31))
        self.pretableView = QTableWidget(self.centralwidget)
        if (self.pretableView.columnCount() < 5):
            self.pretableView.setColumnCount(5)
        if (self.pretableView.rowCount() < 5):
            self.pretableView.setRowCount(5)
        self.pretableView.setObjectName(u"pretableView")
        self.pretableView.setGeometry(QRect(10, 350, 881, 271))
        self.pretableView.setRowCount(5)
        self.pretableView.setColumnCount(5)
        self.pretableView.horizontalHeader().setVisible(True)
        self.pretableView.horizontalHeader().setCascadingSectionResizes(True)
        self.pretableView.horizontalHeader().setDefaultSectionSize(150)
        self.pretableView.horizontalHeader().setProperty("showSortIndicator", False)
        self.pretableView.horizontalHeader().setStretchLastSection(True)
        self.pretableView.verticalHeader().setVisible(True)
        self.pretableView.verticalHeader().setCascadingSectionResizes(False)
        self.pretableView.verticalHeader().setProperty("showSortIndicator", False)
        self.pretableView.verticalHeader().setStretchLastSection(False)
        self.search_stop_btn = QPushButton(self.centralwidget)
        self.search_stop_btn.setObjectName(u"search_stop_btn")
        self.search_stop_btn.setGeometry(QRect(770, 260, 111, 71))
        self.loding_label = QLabel(self.centralwidget)
        self.loding_label.setObjectName(u"loding_label")
        self.loding_label.setGeometry(QRect(380, 450, 111, 81))
        self.loding_label.setAlignment(Qt.AlignBottom|Qt.AlignLeading|Qt.AlignLeft)
        self.show_log_labal = QLabel(self.centralwidget)
        self.show_log_labal.setObjectName(u"show_log_labal")
        self.show_log_labal.setGeometry(QRect(170, 270, 511, 51))
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.search_btn.setText(QCoreApplication.translate("MainWindow", u"\uac80\uc0c9", None))
        self.seller_label.setText(QCoreApplication.translate("MainWindow", u"\ud310\ub9e4\uc790 \ub2c9\ub124\uc784", None))
        self.name_label.setText(QCoreApplication.translate("MainWindow", u"\uc81c\ud488\uc774\ub984", None))
        self.time_label.setText(QCoreApplication.translate("MainWindow", u"\uac70\ub798 \uc2dc\uac04", None))
        self.just_text.setText(QCoreApplication.translate("MainWindow", u"~", None))
        self.excel_save_btn.setText(QCoreApplication.translate("MainWindow", u"\uc5d1\uc140\uc800\uc7a5", None))
        self.startdate.setDisplayFormat(QCoreApplication.translate("MainWindow", u"yyyy-MM-dd", None))
        self.order_type_label.setText(QCoreApplication.translate("MainWindow", u"\uc8fc\ubb38 \uc720\ud615", None))
        self.order_type_comboBox.setCurrentText("")
        self.Trans_status_label.setText(QCoreApplication.translate("MainWindow", u"\uac70\ub798\ud604\ud669", None))
        self.review_status_label.setText(QCoreApplication.translate("MainWindow", u"\uac80\ud1a0\uc0c1\ud0dc", None))
        self.after_sale_service_label.setText(QCoreApplication.translate("MainWindow", u"\ud310\ub9e4 \ud6c4 \uc11c\ube44\uc2a4", None))
        self.search_stop_btn.setText(QCoreApplication.translate("MainWindow", u"\uac80\uc0c9\uc911\uc9c0", None))
        self.loding_label.setText("")
        self.show_log_labal.setText("")
    # retranslateUi

