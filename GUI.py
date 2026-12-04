# wahahingers yeah just edit this idc. in fact EDIT THIS RIGHT NOW DO IT I ENCOURAGE YOU.

from PyQt6 import QtCore, QtGui, QtWidgets
from pathlib import Path
import re
clickering = "click -D 0.01"
scrollering = "mousemove -w"

def dothething(button, clicktype):
    path = Path(__file__).parent / "autoclick.sh"
    text = path.read_text()
    variables = dict(re.findall(r'([A-Z_]+)="([^"]*)"', text))

    if button == "null" or clicktype == "null":
        if (variables["TYPE"]) == "click -D $TOTALTIME":
            print("ydotool", (variables["TYPE"]).replace("$TOTALTIME","0.01"),(variables["BUTTON"]))
        else:
            print("ydotool", (variables["TYPE"]).replace("$TOTALTIME",(variables["BUTTON"])))
        print("sleep",float((variables["TIME"]))*float(variables["UNIT"]))
        return

    if clicktype == clickering:
        ui.label.setText("Click every:")
    if clicktype == scrollering:
        ui.label.setText("Scroll every:")

    # button
    text = re.sub(
        r'BUTTON=".*?"',
        f'BUTTON="{button}"',
        text
    )
    path.write_text(text)

    #type
    text = re.sub(
    r'TYPE=".*?"',
    f'TYPE="{clicktype}"',
    text
    )
    path.write_text(text)

    #command
    variables = dict(re.findall(r'([A-Z_]+)="([^"]*)"', text))
    if (variables["TYPE"]) == "click -D $TOTALTIME":
        print("ydotool", (variables["TYPE"]).replace("$TOTALTIME","0.01"),(variables["BUTTON"]))
    else:
        print("ydotool", (variables["TYPE"]).replace("$TOTALTIME",(variables["BUTTON"])))
    print("sleep",float((variables["TIME"]))*float(variables["UNIT"]))
    return


def set_time(time):
    path = Path(__file__).parent / "autoclick.sh"
    text = path.read_text()

    text = re.sub(
        r'TIME=".*?"',
        f'TIME="{time}"',
        text
    )

    path.write_text(text)

def set_unit(unit):
    path = Path(__file__).parent / "autoclick.sh"
    text = path.read_text()

    text = re.sub(
        r'UNIT=".*?"',
        f'UNIT="{unit}"',
        text
    )

    path.write_text(text)

def load_settings(ui):
    path = Path(__file__).parent / "autoclick.sh"
    text = path.read_text()

    variables = dict(re.findall(r'([A-Z_]+)="([^"]*)"', text))

    # Set TIME
    if "TIME" in variables:
        ui.timebox.setValue(float(variables["TIME"]))

    unit_map = {
        "0.001": "ms",
        "1":"s",
        "60":"mns",
        "360":"hrs"
    }
    if variables.get("UNIT") in unit_map:
        ui.unitpicker.setCurrentText(unit_map[variables["UNIT"]])

    # Set BUTTON
    button_map = {
        "0xC0": ui.LeftClick,
        "0xC1": ui.RightClick,
        "0xC2": ui.MidClick,
        "-x 0 -y 1": ui.ScrollUp,
        "-x 0 -y -1": ui.ScrollDown

    }

    if variables.get("BUTTON") in button_map:
        button_map[variables["BUTTON"]].setChecked(True)

icons = Path(__file__).parent / "icons"

class Ui_Manage(object):
    def setupUi(self, Manage):
        Manage.setWindowTitle("Etotheipi autoclicker")
        Manage.setObjectName("Manage")
        Manage.resize(525, 391)
        Manage.setMinimumSize(QtCore.QSize(525, 391))
        Manage.setMaximumSize(QtCore.QSize(525, 391))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(str(icons / "e^ipiclicker.svg")), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        Manage.setWindowIcon(icon)
        Manage.setAutoFillBackground(False)
        Manage.setWindowTitle("Etotheipi autoclicker")
        self.buttonBox = QtWidgets.QDialogButtonBox(parent=Manage)
        self.buttonBox.setGeometry(QtCore.QRect(320, 350, 191, 31))
        self.buttonBox.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.StandardButton.Close|QtWidgets.QDialogButtonBox.StandardButton.RestoreDefaults)
        self.buttonBox.setObjectName("buttonBox")
        self.buttonBox.clicked.connect(self.defaults_clicked)
        self.buttonBox_2 = QtWidgets.QDialogButtonBox(parent=Manage)
        self.buttonBox_2.setGeometry(QtCore.QRect(10, 350, 91, 30))
        self.buttonBox_2.setStandardButtons(QtWidgets.QDialogButtonBox.StandardButton.Help)
        self.buttonBox_2.setObjectName("buttonBox_2")
        self.frame = QtWidgets.QFrame(parent=Manage)
        self.frame.setGeometry(QtCore.QRect(10, 110, 231, 141))
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame.setObjectName("frame")
        self.timebox = QtWidgets.QDoubleSpinBox(parent=self.frame)
        self.timebox.setGeometry(QtCore.QRect(10, 50, 140, 81))
        self.timebox.setStyleSheet("QDoubleSpinBox {\n"
"font-size: 24px\n"
"}")
        self.timebox.setProperty("value", 15.0)
        self.timebox.setMaximum(10000)
        self.timebox.setObjectName("timebox")
        self.timebox.valueChanged.connect(self.Time_GotChanged)
        self.unitpicker = QtWidgets.QComboBox(parent=self.frame)
        self.unitpicker.setGeometry(QtCore.QRect(160, 50, 70, 81))
        self.unitpicker.setCurrentText("ms")
        self.unitpicker.setObjectName("unitpicker")
        self.unitpicker.addItem("ms")
        self.unitpicker.addItem("s")
        self.unitpicker.addItem("mns")
        self.unitpicker.addItem("hrs")
        self.unitpicker.setStyleSheet("QComboBox {\n"
"   font-size: 24px\n"
"}")
        self.unitpicker.currentTextChanged.connect(self.Unit_GotChanged)
        self.label = QtWidgets.QLabel(parent=self.frame)
        self.label.setGeometry(QtCore.QRect(40, 0, 141, 41))
        self.label.setStyleSheet("QLabel {\n"
"    font-size: 24px;\n"
"}")
        self.label.setScaledContents(False)
        self.label.setText("Click every:")
        self.label.setObjectName("label")
        self.tabWidget = QtWidgets.QTabWidget(parent=Manage)
        self.tabWidget.setGeometry(QtCore.QRect(240, 20, 271, 321))
        self.tabWidget.setAutoFillBackground(False)
        self.tabWidget.setStyleSheet("QTabWidget {\n"
"    background: transparent;\n"
"}\n"
"\n"
"QTabWidget::pane {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.tabWidget.setObjectName("tabWidget")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.RightClick = QtWidgets.QRadioButton(parent=self.tab)
        self.RightClick.setGeometry(QtCore.QRect(98, 11, 91, 131))
        self.RightClick.setStyleSheet("QRadioButton {\n"
"    background-color: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    background-color: transparent;\n"
"    icon: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"QRadioButton:indicator {\n"
"image: none;\n"
"width: 0;\n"
"height: 0;\n"
"}\n"
"QRadioButton {\n"
f"image: url({icons / 'Rightclick.svg'});\n"
"}\n"
"QRadioButton:checked {\n"
f"image: url({icons / 'Rightclicked.svg'});\n"
"}")
        self.RightClick.setText("")
        self.RightClick.setIconSize(QtCore.QSize(90, 159))
        self.RightClick.setCheckable(True)
        self.RightClick.setChecked(False)
        self.RightClick.setObjectName("RightClick")
        self.RightClick.clicked.connect(self.RightClick_GotClicked)
        self.LeftClick = QtWidgets.QRadioButton(parent=self.tab)
        self.LeftClick.setEnabled(True)
        self.LeftClick.setGeometry(QtCore.QRect(15, 11, 91, 131))
        self.LeftClick.setAutoFillBackground(False)
        self.LeftClick.setStyleSheet("QRadioButton {\n"
"    background-color: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    background-color: transparent;\n"
"    icon: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"QRadioButton:indicator {\n"
"image: none;\n"
"width: 0;\n"
"height: 0;\n"
"}\n"
"QRadioButton {\n"
f"image: url({icons / 'Leftclick.svg'});\n"
"}\n"
"QRadioButton:checked {\n"
f"image: url({icons / 'Leftclicked.svg'});\n"
"}")
        self.LeftClick.setText("")
        self.LeftClick.setIconSize(QtCore.QSize(89, 159))
        self.LeftClick.setCheckable(True)
        self.LeftClick.setChecked(True)
        self.LeftClick.setObjectName("LeftClick")
        self.LeftClick.clicked.connect(self.LeftClick_GotClicked)
        self.ScrollDown = QtWidgets.QRadioButton(parent=self.tab)
        self.ScrollDown.setGeometry(QtCore.QRect(210, 130, 50, 70))
        self.ScrollDown.setStyleSheet("QRadioButton {\n"
"    background-color: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    background-color: transparent;\n"
"    icon: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"QRadioButton:indicator {\n"
"image: none;\n"
"width: 0;\n"
"height: 0;\n"
"}\n"
"QRadioButton {\n"
f"image: url({icons / 'Scrolldown.svg'});\n"
"}\n"
"QRadioButton:checked {\n"
f"image: url({icons / 'Scrolleddown.svg'});\n"
"}")
        self.ScrollDown.setText("")
        self.ScrollDown.setIconSize(QtCore.QSize(90, 159))
        self.ScrollDown.setCheckable(True)
        self.ScrollDown.setChecked(False)
        self.ScrollDown.setObjectName("ScrollDown")
        self.ScrollDown.clicked.connect(self.ScrollDown_GotClicked)
        self.ScrollUp = QtWidgets.QRadioButton(parent=self.tab)
        self.ScrollUp.setGeometry(QtCore.QRect(210, 40, 50, 70))
        self.ScrollUp.setStyleSheet("QRadioButton {\n"
"    background-color: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    background-color: transparent;\n"
"    icon: transparent;\n"
"    border: 2px solid transparent\n"
"}\n"
"QRadioButton:indicator {\n"
"image: none;\n"
"width: 0;\n"
"height: 0;\n"
"}\n"
"QRadioButton {\n"
f"image: url({icons / 'Scrollup.svg'});\n"
"}\n"
"QRadioButton:checked {\n"
f"image: url({icons / 'Scrolledup.svg'});\n"
"}")
        self.ScrollUp.setText("")
        self.ScrollUp.setIconSize(QtCore.QSize(90, 159))
        self.ScrollUp.setCheckable(True)
        self.ScrollUp.setChecked(False)
        self.ScrollUp.setObjectName("ScrollUp")
        self.ScrollUp.clicked.connect(self.ScrollUp_GotClicked)
        self.label_2 = QtWidgets.QLabel(parent=self.tab)
        self.label_2.setGeometry(QtCore.QRect(217, 0, 141, 41))
        self.label_2.setStyleSheet("QLabel {\n"
"    font-size: 26 px;\n"
"}")
        self.label_2.setScaledContents(False)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(parent=self.tab)
        self.label_3.setGeometry(QtCore.QRect(208, 200, 141, 41))
        self.label_3.setStyleSheet("QLabel {\n"
"    font-size: 26 px;\n"
"}")
        self.label_3.setScaledContents(False)
        self.label_3.setObjectName("label_3")
        self.pushButton_7 = QtWidgets.QPushButton(parent=self.tab)
        self.pushButton_7.setEnabled(False)
        self.pushButton_7.setGeometry(QtCore.QRect(17, 141, 171, 131))
        self.pushButton_7.setStyleSheet("QPushButton {\n"
"    border: none\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"    border: none\n"
"}\n"
"QPushButton {\n"
f"image: url({icons / 'ebottom.svg'});\n"
"}\n"
"")
        self.pushButton_7.setText("")
        self.pushButton_7.setIconSize(QtCore.QSize(183, 159))
        self.pushButton_7.setCheckable(True)
        self.pushButton_7.setChecked(True)
        self.pushButton_7.setObjectName("pushButton_7")
        self.MidClick = QtWidgets.QRadioButton(parent=self.tab)
        self.MidClick.setGeometry(QtCore.QRect(81, 39, 40, 60))
        self.MidClick.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.MidClick.setStyleSheet("QRadioButton {\n"
"    background-color: transparent;\n"
"    border: 2px solid white;\n"
"    color: white\n"
"}\n"
"\n"
"QRadioButton:checked {\n"
"    background-color: #f0f0f0;\n"
"    border: 2px solid black;\n"
"    color: black\n"
"}\n"
"QRadioButton:indicator {\n"
"    width: 0px;\n"
"    image: none;\n"
"}")
        self.MidClick.setIconSize(QtCore.QSize(47, 124))
        self.MidClick.setCheckable(True)
        self.MidClick.setChecked(False)
        self.MidClick.setAutoExclusive(True)
        self.MidClick.setObjectName("MidClick")
        self.MidClick.clicked.connect(self.MidClick_GotClicked)
        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.keySequenceEdit = QtWidgets.QKeySequenceEdit(parent=self.tab_2)
        self.keySequenceEdit.setGeometry(QtCore.QRect(50, 70, 181, 181))
        self.keySequenceEdit.setMinimumSize(QtCore.QSize(0, 0))
        self.keySequenceEdit.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.keySequenceEdit.setMouseTracking(False)
        self.keySequenceEdit.setFocusPolicy(QtCore.Qt.FocusPolicy.ClickFocus)
        self.keySequenceEdit.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
        self.keySequenceEdit.setAutoFillBackground(False)
        self.keySequenceEdit.setStyleSheet("QKeySequenceEdit {\n"
"    border-radius: 50px;\n"
"}\n"
"\n"
"QKeySequenceEdit QLineEdit {\n"
"    background: rgb(84, 84, 84);\n"
"    border: 10px solid rgb(48, 48, 48);\n"
"    border-radius: 50px;\n"
"    padding: 5px;\n"
"    height: 500px;\n"
"    font-size: 50px;\n"
"    font-weight: bold;\n"
"}")
        self.keySequenceEdit.setClearButtonEnabled(False)
        self.keySequenceEdit.setMaximumSequenceLength(1)
        self.keySequenceEdit.setObjectName("keySequenceEdit")
        self.tabWidget.addTab(self.tab_2, "")

        self.retranslateUi(Manage)
        self.tabWidget.setCurrentIndex(0)
        self.buttonBox.accepted.connect(Manage.accept) # type: ignore
        self.buttonBox.rejected.connect(Manage.reject) # type: ignore
        QtCore.QMetaObject.connectSlotsByName(Manage)

    def retranslateUi(self, Manage):
        _translate = QtCore.QCoreApplication.translate
        self.label_2.setText(_translate("Manage", "scr. up"))
        self.label_3.setText(_translate("Manage", "scr. down"))
        self.MidClick.setText(_translate("Manage", "Mid"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), _translate("Manage", "Mouse"))
        self.keySequenceEdit.setKeySequence(_translate("Manage", "E"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), _translate("Manage", "Keys"))

    def LeftClick_GotClicked(self):
        dothething("0xC0", clickering)

    def RightClick_GotClicked(self):
        dothething("0xC1", clickering)

    def MidClick_GotClicked(self):
        dothething("0xC2", clickering)

    def ScrollUp_GotClicked(self):
        dothething("-x 0 -y 1", scrollering)

    def ScrollDown_GotClicked(self):
        dothething("-x 0 -y -1", scrollering)

    def Time_GotChanged(self, value):
        set_time(value)
        dothething("null", "null")

    def Unit_GotChanged(self, value):
        if value == "ms":
            unit = 0.001
        if value == "s":
            unit = 1
        if value == "mns":
            unit = 60
        if value == "hrs":
            unit = 360
        print(value, unit)
        dothething("null", "null")
        set_unit(unit)

    def defaults_clicked(self, button):
        if self.buttonBox.standardButton(button) == QtWidgets.QDialogButtonBox.StandardButton.RestoreDefaults:
            self.timebox.setValue(15)
            self.LeftClick.setChecked(True)
            dothething("0XC0", clickering)
            self.timebox.setEnabled(True)


if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QDialog

    app = QApplication(sys.argv)

    Manage = QDialog()
    ui = Ui_Manage()
    ui.setupUi(Manage)
    load_settings(ui)
    Manage.show()
    sys.exit(app.exec())
