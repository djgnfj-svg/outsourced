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
from PySide6.QtWidgets import (QAbstractItemView, QAbstractScrollArea, QApplication, QFrame,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(507, 682)
        MainWindow.setLayoutDirection(Qt.LeftToRight)
        MainWindow.setAutoFillBackground(False)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(20, 30, 101, 51))
        font = QFont()
        font.setFamilies([u"Adobe Arabic"])
        font.setPointSize(28)
        self.label.setFont(font)
        self.input = QLineEdit(self.centralwidget)
        self.input.setObjectName(u"input")
        self.input.setGeometry(QRect(130, 30, 261, 51))
        self.start_btn = QPushButton(self.centralwidget)
        self.start_btn.setObjectName(u"start_btn")
        self.start_btn.setGeometry(QRect(400, 30, 91, 51))
        self.port_table = QTableWidget(self.centralwidget)
        if (self.port_table.columnCount() < 4):
            self.port_table.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.port_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.port_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.port_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.port_table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        if (self.port_table.rowCount() < 17):
            self.port_table.setRowCount(17)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.port_table.setItem(0, 0, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.port_table.setItem(1, 0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.port_table.setItem(2, 0, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.port_table.setItem(3, 0, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.port_table.setItem(4, 0, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.port_table.setItem(5, 0, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.port_table.setItem(6, 0, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.port_table.setItem(7, 0, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.port_table.setItem(8, 0, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.port_table.setItem(9, 0, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.port_table.setItem(10, 0, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.port_table.setItem(11, 0, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.port_table.setItem(12, 0, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.port_table.setItem(13, 0, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.port_table.setItem(14, 0, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.port_table.setItem(15, 0, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.port_table.setItem(16, 0, __qtablewidgetitem20)
        self.port_table.setObjectName(u"port_table")
        self.port_table.setEnabled(True)
        self.port_table.setGeometry(QRect(50, 100, 421, 541))
        font1 = QFont()
        font1.setBold(True)
        font1.setItalic(False)
        font1.setUnderline(False)
        font1.setStrikeOut(False)
        font1.setStyleStrategy(QFont.PreferDefault)
        self.port_table.setFont(font1)
        self.port_table.setTabletTracking(True)
        self.port_table.setFocusPolicy(Qt.NoFocus)
        self.port_table.setContextMenuPolicy(Qt.NoContextMenu)
        self.port_table.setLayoutDirection(Qt.LeftToRight)
        self.port_table.setAutoFillBackground(False)
        self.port_table.setFrameShape(QFrame.NoFrame)
        self.port_table.setFrameShadow(QFrame.Sunken)
        self.port_table.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.port_table.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.port_table.setSizeAdjustPolicy(QAbstractScrollArea.AdjustIgnored)
        self.port_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.port_table.setDragEnabled(True)
        self.port_table.setAlternatingRowColors(True)
        self.port_table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.port_table.setTextElideMode(Qt.ElideNone)
        self.port_table.setVerticalScrollMode(QAbstractItemView.ScrollPerItem)
        self.port_table.setShowGrid(True)
        self.port_table.setSortingEnabled(True)
        self.port_table.setWordWrap(False)
        self.port_table.setCornerButtonEnabled(False)
        self.port_table.setRowCount(17)
        self.port_table.horizontalHeader().setVisible(True)
        self.port_table.horizontalHeader().setCascadingSectionResizes(True)
        self.port_table.horizontalHeader().setMinimumSectionSize(40)
        self.port_table.horizontalHeader().setProperty("showSortIndicator", True)
        self.port_table.horizontalHeader().setStretchLastSection(True)
        self.port_table.verticalHeader().setVisible(False)
        self.port_table.verticalHeader().setCascadingSectionResizes(True)
        self.port_table.verticalHeader().setHighlightSections(True)
        self.port_table.verticalHeader().setProperty("showSortIndicator", True)
        self.port_table.verticalHeader().setStretchLastSection(True)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"IP \uc8fc\uc18c", None))
        self.start_btn.setText(QCoreApplication.translate("MainWindow", u"\uac80\uc0c9", None))
        ___qtablewidgetitem = self.port_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\ud3ec\ud2b8", None));
        ___qtablewidgetitem1 = self.port_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\uacb0\uc5ec\ubd80", None));
        ___qtablewidgetitem2 = self.port_table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\ub9c8\uc774\ub2dd", None));
        ___qtablewidgetitem3 = self.port_table.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\ube14\ub85d\ub192\uc774", None));

        __sortingEnabled = self.port_table.isSortingEnabled()
        self.port_table.setSortingEnabled(False)
        ___qtablewidgetitem4 = self.port_table.item(0, 0)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"80", None));
        ___qtablewidgetitem5 = self.port_table.item(1, 0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"81", None));
        ___qtablewidgetitem6 = self.port_table.item(2, 0)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"82", None));
        ___qtablewidgetitem7 = self.port_table.item(3, 0)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"83", None));
        ___qtablewidgetitem8 = self.port_table.item(4, 0)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"84", None));
        ___qtablewidgetitem9 = self.port_table.item(5, 0)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"85", None));
        ___qtablewidgetitem10 = self.port_table.item(6, 0)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"86", None));
        ___qtablewidgetitem11 = self.port_table.item(7, 0)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"87", None));
        ___qtablewidgetitem12 = self.port_table.item(8, 0)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"88", None));
        ___qtablewidgetitem13 = self.port_table.item(9, 0)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"89", None));
        ___qtablewidgetitem14 = self.port_table.item(10, 0)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"90", None));
        ___qtablewidgetitem15 = self.port_table.item(11, 0)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"91", None));
        ___qtablewidgetitem16 = self.port_table.item(12, 0)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"92", None));
        ___qtablewidgetitem17 = self.port_table.item(13, 0)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"93", None));
        ___qtablewidgetitem18 = self.port_table.item(14, 0)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("MainWindow", u"94", None));
        ___qtablewidgetitem19 = self.port_table.item(15, 0)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("MainWindow", u"95", None));
        ___qtablewidgetitem20 = self.port_table.item(16, 0)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("MainWindow", u"96", None));
        self.port_table.setSortingEnabled(__sortingEnabled)

    # retranslateUi

