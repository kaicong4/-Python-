import os

from PyQt5.QtWidgets import QWidget, QApplication, QPushButton, QLineEdit, QLabel, QCheckBox
from api import get_tack, get_cgq, set_Onck, zh, get_pd,get_pd_cgq
from PyQt5 import uic
from PyQt5.QtCore import QTimer
import pickle
from PyQt5.QtWidgets import QMessageBox


class Main(QWidget):
    def __init__(self):
        super().__init__()
        self.ui1: uic = uic.loadUi("./ui/1.ui")
        self.ui2: uic = uic.loadUi("./ui/2.ui")
        self.ui3: uic = uic.loadUi("./ui/3.ui")

        self.Open1 = 1
        self.Open2 = 1
        self.Open3 = 1
        self.r = 0

        self.bt_bc: QPushButton = self.ui2.bt_bc
        self.et_temp: QLineEdit = self.ui2.et_temp
        self.et_hum: QLineEdit = self.ui2.et_hum
        self.et_fan: QLineEdit = self.ui2.et_fan
        self.et_body: QLineEdit = self.ui2.et_body
        self.et_co2: QLineEdit = self.ui2.et_co2
        self.et_ID: QLineEdit = self.ui2.et_ID
        self.et_lamp: QLineEdit = self.ui2.et_lamp
        self.et_fire: QLineEdit = self.ui2.et_fire
        self.et_bjd: QLineEdit = self.ui2.et_bjd
        self.et_hwds: QLineEdit = self.ui2.et_hwds

        try:
            with open('./pkl/data.pkl', 'rb') as f:
                data = pickle.load(f)
                self.et_temp.setText(data['temp'])
                self.temp = data['temp']
                self.et_hum.setText(data['hum'])
                self.hum = data['hum']
                self.et_fan.setText(data['fan'])
                self.fan = data['fan']
                self.et_bjd.setText(data['bjd'])
                self.bjd = data['bjd']
                self.et_lamp.setText(data['lamp'])
                self.lamp = data['lamp']
                self.et_body.setText(data['body'])
                self.body = data['body']
                self.et_co2.setText(data['co2'])
                self.co2 = data['co2']
                self.et_hwds.setText(data['hwds'])
                self.hwds = data['hwds']
                self.et_fire.setText(data['fire'])
                self.fire = data['fire']
                self.et_ID.setText(data['ID'])
                self.ID = data['ID']
        except FileNotFoundError:
            pass

        self.bt_set: QPushButton = self.ui1.bt_set
        self.et_zh: QLineEdit = self.ui1.et_zh
        self.et_mm: QLineEdit = self.ui1.et_mm
        self.bt_dl: QPushButton = self.ui1.bt_dl
        self.ck_mm: QCheckBox = self.ui1.cb_mm

        self.iv_temp: QLabel = self.ui3.iv_temp
        self.iv_hum: QLabel = self.ui3.iv_hum
        self.iv_fan: QLabel = self.ui3.iv_fan
        self.iv_body: QLabel = self.ui3.iv_body
        self.iv_co2: QLabel = self.ui3.iv_co2
        self.iv_fire: QLabel = self.ui3.iv_fire
        self.iv_hwds: QLabel = self.ui3.iv_hwds
        self.bt_fan: QPushButton = self.ui3.bt_fan
        self.bt_bjd: QPushButton = self.ui3.bt_bjd
        self.bt_lamp: QPushButton = self.ui3.bt_lamp
        self.im_bjd: QLabel = self.ui3.im_bjd
        self.im_lamp: QLabel = self.ui3.im_lamp
        self.bt_fh: QPushButton = self.ui3.bt_fh
        self.im_bjd.setStyleSheet("border-image:url(./src/bjd_off.png)")
        self.im_lamp.setStyleSheet("border-image:url(./src/lamp_off.png)")
        self.bt_fan.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
        self.bt_lamp.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
        self.bt_bjd.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
        self.load_credentials()

        self.zh = ''
        self.mm = ''
        self.bt_dl.clicked.connect(self.dl)
        self.bt_set.clicked.connect(self.Open_ui2)
        self.bt_bc.clicked.connect(self.bsf)
        self.bt_fan.clicked.connect(self.OPen_fan)
        self.bt_lamp.clicked.connect(self.OPen_lamp)
        self.bt_bjd.clicked.connect(self.OPen_bjd)
        self.bt_fh.clicked.connect(self.zym)

    def zym(self):
        self.ui1.show()
        self.ui3.hide()
        self.timer.stop()

    def OPen_fan(self):
        self.Open1 += 1
        if (self.Open1 % 2 == 0):
            self.bt_fan.setStyleSheet("border-image:url(./src/btn_list_switch_on.png)")
            self.iv_fan.setText("开")
            set_Onck(self.ack, self.ID, self.fan, 1)
        else:
            self.bt_fan.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
            self.iv_fan.setText("关")
            set_Onck(self.ack, self.ID, self.fan, 0)

    def OPen_lamp(self):
        self.Open2 += 1
        if (self.Open2 % 2 == 0):
            self.bt_lamp.setStyleSheet("border-image:url(./src/btn_list_switch_on.png)")
            self.im_lamp.setStyleSheet("border-image:url(./src/lamp_on.png)")
            set_Onck(self.ack, self.ID, self.lamp, 1)
        else:
            self.bt_lamp.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
            self.im_lamp.setStyleSheet("border-image:url(./src/lamp_off.png)")
            set_Onck(self.ack, self.ID, self.lamp, 0)

    def OPen_bjd(self):
        self.Open3 += 1
        if (self.Open3 % 2 == 0):
            self.bt_bjd.setStyleSheet("border-image:url(./src/btn_list_switch_on.png)")
            self.im_bjd.setStyleSheet("border-image:url(./src/bjd_on.png)")
            set_Onck(self.ack, self.ID, self.bjd, 1)
        else:
            self.bt_bjd.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
            self.im_bjd.setStyleSheet("border-image:url(./src/bjd_off.png)")
            set_Onck(self.ack, self.ID, self.bjd, 0)

    def bsf(self):
        data = {
            'temp': self.et_temp.text(),
            'hum': self.et_hum.text(),
            'fan': self.et_fan.text(),
            'bjd': self.et_bjd.text(),
            'lamp': self.et_lamp.text(),
            'body': self.et_body.text(),
            'co2': self.et_co2.text(),
            'hwds': self.et_hwds.text(),
            'fire': self.et_fire.text(),
            'ID': self.et_ID.text()
        }
        with open('./pkl/data.pkl', 'wb') as f:
            pickle.dump(data, f)
        self.temp = self.et_temp.text()
        self.hum = self.et_hum.text()
        self.fan = self.et_fan.text()
        self.bjd = self.et_bjd.text()
        self.lamp = self.et_lamp.text()
        self.body = self.et_body.text()
        self.co2 = self.et_co2.text()
        self.hwds = self.et_hwds.text()
        self.fire = self.et_fire.text()
        self.ID = self.et_ID.text()

        self.et_temp.setText(self.temp)
        self.et_hum.setText(self.hum)
        self.et_fan.setText(self.fan)
        self.et_bjd.setText(self.bjd)
        self.et_lamp.setText(self.lamp)
        self.et_body.setText(self.body)
        self.et_co2.setText(self.co2)
        self.et_hwds.setText(self.hwds)
        self.et_fire.setText(self.fire)
        self.et_ID.setText(self.ID)
        self.lisb = self.temp, self.ID, self.hum, self.lamp, self.co2, self.bjd, self.body, self.fire, self.hwds, self.lamp
        for a in self.lisb:
            if not str(a) == 0:
                self.ui2.hide()
            else:
                QMessageBox.warning(self, "警告！", "请不要保留空字符")
                break

    def get_value(self):
        #if (get_cgq(self.fan, self.ack, self.ID) == 0):
        #    self.bt_fan.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
        #     self.iv_fan.setText("关")
        # else:
        #     self.bt_fan.setStyleSheet("border-image:url(./src/btn_list_switch_on.png)")
        #    self.iv_fan.setText("开")
        #
        # if (get_cgq(self.lamp, self.ack, self.ID) == 0):
        #             self.bt_lamp.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
        #    self.im_lamp.setStyleSheet("border-image:url(./src/lamp_off.png)")
        # else:
        #    self.bt_lamp.setStyleSheet("border-image:url(./src/btn_list_switch_on.png)")
        #   self.im_lamp.setStyleSheet("border-image:url(./src/lamp_on.png)")
        #
        # if (get_cgq(self.bjd, self.ack, self.ID) == 0):
        #   self.bt_bjd.setStyleSheet("border-image:url(./src/btn_list_switch_off.png)")
        #   self.im_bjd.setStyleSheet("border-image:url(./src/bjd_off.png)")
        # else:
        #    self.bt_bjd.setStyleSheet("border-image:url(./src/btn_list_switch_on.png)")
        #   self.im_bjd.setStyleSheet("border-image:url(./src/bjd_on.png)")

        self.iv_temp.setText(str(get_cgq(self.temp, self.ack, self.ID)))
        self.iv_hum.setText(str(get_cgq(self.hum, self.ack, self.ID)))
        if (get_cgq(self.body, self.ack, self.ID) == 0):
            self.iv_body.setText("无人")
        else:
            self.iv_body.setText("有人")
        self.iv_co2.setText(str(get_cgq(self.co2, self.ack, self.ID)))
        if (get_cgq(self.fire, self.ack, self.ID) == 0):
            self.iv_fire.setText("False")
        else:
            self.iv_fire.setText("True")
        if (get_cgq(self.hwds, self.ack, self.ID) == 0):
            self.iv_hwds.setText("False")
        else:
            self.iv_hwds.setText("True")

    def dl(self):
        self.save_credentials()
        self.zh = self.et_zh.text()
        self.mm = self.et_mm.text()
        self.et_zh.setText(self.zh)
        self.et_mm.setText(self.mm)
        if (zh(self.zh, self.mm) == 1):
            QMessageBox.warning(self, "警告！", "您输入的账号或密码有误，请重新输入！")
        else:
            self.ack = get_tack(self.zh, self.mm)
            if get_pd(self.ack, self.ID) == 1:
                QMessageBox.critical(self, "错误：", f"您输入的设备ID：{self.ID}有误，请检查！")
            else:
                lisb = self.temp, self.hum, self.lamp, self.co2, self.bjd, self.body, self.fire, self.hwds, self.lamp
                trans = str.maketrans('', '', ' ')
                for s in lisb:
                    if ','.join(s).translate(trans):
                        if get_pd(self.ack, self.ID) == 0:
                            if get_pd_cgq(s, self.ack, self.ID) == None:
                                QMessageBox.critical(self, "错误：", f"您输入的设备标识：{s}有误，请检查！")
                                self.r=0
                                break
                            else:
                                self.r = 3
                    else:
                        QMessageBox.critical(self, "错误！：", "您输入的设备标识码或设备ID为空，请检查！")
                        self.r = 0
                        break
                if self.r == 3:
                    self.c = 1
                    self.ui3.show()
                    self.ui1.hide()
                    self.timer = QTimer(self)
                    self.timer.timeout.connect(self.get_value)
                    self.timer.start(3000)
                    self.r = 1


    def Open_ui2(self):
        self.ui2.show()

    def save_credentials(self):
        if self.ck_mm.isChecked():
            with open('./pkl/credentials.pkl', 'wb') as f:
                pickle.dump({'username': self.et_zh.text(), 'password': self.et_mm.text()}, f)
        else:
            try:
                os.remove('./pkl/credentials.pkl')
            except FileNotFoundError:
                pass

    def load_credentials(self):
        try:
            with open('./pkl/credentials.pkl', 'rb') as f:
                data = pickle.load(f)
                self.et_zh.setText(data['username'])
                self.et_mm.setText(data['password'])
                self.ck_mm.setChecked(True)
        except FileNotFoundError:
            pass


if __name__ == '__main__':
    app = QApplication([])
    w = Main()
    w.ui1.show()
    app.exec()
