from PyQt5 import QtCore, QtGui, QtWidgets
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(890, 694)
        MainWindow.setStyleSheet("background-color:rgb(36, 49, 25);")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(200, 10, 511, 91))
        self.label.setStyleSheet("background-color:light black;\n"
"font: 75 italic 27pt \"LEMON MILK Bold\";\n"
"color:#c9f2c7;\n"
"border:3px solid white;\n"
"border-radius:15px;")
        self.label.setObjectName("label")
        self.translate = QtWidgets.QPushButton(self.centralwidget)
        self.translate.setGeometry(QtCore.QRect(390, 430, 121, 41))
        self.translate.setStyleSheet("background-color:light black;\n"
"font: 75 italic 20pt \"LEMON MILK Bold\";\n"
"color:#c9f2c7;\n"
"border:3px solid white;\n"
"border-radius:15px;")
        self.translate.setObjectName("translate")
        self.outp = QtWidgets.QLabel(self.centralwidget)
        self.outp.setGeometry(QtCore.QRect(530, 340, 351, 221))
        self.outp.setStyleSheet("background-color:#629460;\n"
"font: 75 italic 12pt \"LEMON MILK Bold\";\n"
"color:#c9f2c7;\n"
"border:3px solid white;\n"
"border-radius:15px;")
        self.outp.setText("")
        self.outp.setObjectName("outp")
        self.inp = QtWidgets.QLineEdit(self.centralwidget)
        self.inp.setGeometry(QtCore.QRect(20, 350, 351, 221))
        self.inp.setStyleSheet("background-color:#629460;\n"
"font: 75 italic 12pt \"LEMON MILK Bold\";\n"
"color:#c9f2c7;\n"
"border:3px solid white;\n"
"border-radius:15px;")
        self.inp.setObjectName("inp")
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(80, 130, 191, 51))
        self.label_3.setStyleSheet("background-color:light black;\n"
"font: 75 italic 27pt \"LEMON MILK Bold\";\n"
"color:#c9f2c7;\n"
"border:3px solid white;\n"
"border-radius:15px;")
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(640, 130, 131, 51))
        self.label_4.setStyleSheet("background-color:light black;\n"
"font: 75 italic 27pt \"LEMON MILK Bold\";\n"
"color:#c9f2c7;\n"
"border:3px solid white;\n"
"border-radius:15px;")
        self.label_4.setObjectName("label_4")
        self.froml = QtWidgets.QComboBox(self.centralwidget)
        self.froml.setGeometry(QtCore.QRect(100, 240, 161, 41))
        self.froml.setStyleSheet("background-color:light black;\n"
"font: 75 italic 16pt \"LEMON MILK Bold\";\n"
"color:#96be8c;\n"
"border:3px solid white;\n"
"border-radius:10px;")
        self.froml.setObjectName("froml")
        self.froml.addItem("")
        self.froml.addItem("")
        self.froml.addItem("")
        self.froml.addItem("")
        self.froml.addItem("")
        self.froml.addItem("")
        self.froml.addItem("")
        self.comboBox_2 = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox_2.setGeometry(QtCore.QRect(620, 240, 171, 41))
        self.comboBox_2.setStyleSheet("background-color:light black;\n"
"font: 75 italic 16pt \"LEMON MILK Bold\";\n"
"color:#96be8c;\n"
"border:3px solid white;\n"
"border-radius:10px;")
        self.comboBox_2.setObjectName("comboBox_2")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.speak = QtWidgets.QPushButton(self.centralwidget)
        self.speak.setGeometry(QtCore.QRect(680, 580, 141, 41))
        self.speak.setStyleSheet("QPushButton{    \n"
"    background-color:light black;\n"
"    font: 75 italic 20pt \"LEMON MILK Bold\";\n"
"    color:#c9f2c7;\n"
"    border:3px solid white;    \n"
"    border-radius:15px;\n"
"}\n"
"QPushButton:hover{\n"
"    background-color:#aceca1;\n"
"    color:#243119;\n"
"}")
        self.speak.setObjectName("speak")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 890, 26))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label.setText(_translate("MainWindow", "  Lang-Translate"))
        self.translate.setText(_translate("MainWindow", "← →"))
        self.label_3.setText(_translate("MainWindow", "From"))
        self.label_4.setText(_translate("MainWindow", " To"))
        self.froml.setItemText(0, _translate("MainWindow", "English"))
        self.froml.setItemText(1, _translate("MainWindow", "Hindi"))
        self.froml.setItemText(2, _translate("MainWindow", "Spanish"))
        self.froml.setItemText(3, _translate("MainWindow", "German"))
        self.froml.setItemText(4, _translate("MainWindow", "Russian"))
        self.froml.setItemText(5, _translate("MainWindow", "Chinese"))
        self.froml.setItemText(6,_translate("MainWindow","French"))
        self.comboBox_2.setItemText(0, _translate("MainWindow", "English"))
        self.comboBox_2.setItemText(1, _translate("MainWindow", "Hindi"))
        self.comboBox_2.setItemText(2, _translate("MainWindow", "Spanish"))
        self.comboBox_2.setItemText(3, _translate("MainWindow", "German"))
        self.comboBox_2.setItemText(4, _translate("MainWindow", "Russian"))
        self.comboBox_2.setItemText(5, _translate("MainWindow", "Chinese"))
        self.comboBox_2.setItemText(6,_translate("MainWindow","French"))
        self.speak.setText(_translate("MainWindow", "Speak"))
        self.translate.clicked.connect(self.trans)
        self.speak.clicked.connect(self.speakt)
        
    def trans(self):
        from_text = self.inp.text()
        lang_text = self.comboBox_2.currentText()
        lang_map = {
            "English": "en", "Hindi": "hi", "Spanish": "es", 
            "German": "de", "Russian": "ru", "Chinese": "zh-CN", "French": "fr"
        }
        lang = lang_map.get(lang_text, "en")
        
        translated_text = GoogleTranslator(source='auto', target=lang).translate(from_text)
        self.outp.setText(translated_text)
           
    def speakt(self):
        translated_text = self.outp.text()
        if not translated_text:
            return

        lang_text = self.comboBox_2.currentText()
        lang_map = {
            "English": "en", "Hindi": "hi", "Spanish": "es", 
            "German": "de", "Russian": "ru", "Chinese": "zh-CN", "French": "fr"
        }
        lang = lang_map.get(lang_text, "en")
        
        audio = gTTS(text=translated_text, lang=lang, slow=False)
        audio.save("Speaking.mp3")
        os.system("start Speaking.mp3")

    def clicked(self):
        print("Clicked")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())