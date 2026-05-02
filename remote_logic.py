from PyQt6.QtWidgets import *
from Remote import *

class Logic(QMainWindow, Ui_RemoteApp):
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3
    
    def __init__(self):
        """
        Method to initialize the tv object, no return value.
        """
        super().__init__()
        self.setupUi(self)
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Logic.MIN_VOLUME
        self.__channel: int = Logic.MIN_CHANNEL
        
        self.power_button.clicked.connect(self.power)
        self.mute_button.clicked.connect(self.mute)
        self.channel_up_button.clicked.connect(self.channel_up)
        self.channel_down_button.clicked.connect(self.channel_down)
        self.volume_up_button.clicked.connect(self.volume_up)
        self.volume_down_button.clicked.connect(self.volume_down)
        
    def power(self):
        """
        Method to turn tv off and disable other actions, no return value.
        """
        if self.__status:
            self.__status = False
            self.power_button.setText("Power (Off)")
        else:
            self.__status = True
            self.power_button.setText("Power (On)")
    
    def mute(self):
        """
        Method to mute the tv.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.volume_slider.setProperty("value", self.__volume)
            else:
                self.__muted = True
                self.volume_slider.setProperty("value", 0)
    
    def channel_up(self):
        """
        Method to increase the tv channel or loop, and change the image, no return value.
        """
        if self.__status:
            if self.__channel < Logic.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Logic.MIN_CHANNEL
                
            if self.__channel == 0:
                self.image_label.setPixmap(QtGui.QPixmap("nickelodeon_logo.png"))
            elif self.__channel == 1:
                self.image_label.setPixmap(QtGui.QPixmap("cartoon_network_logo.jpg"))
            elif self.__channel == 2:
                self.image_label.setPixmap(QtGui.QPixmap("disney_logo.png"))
            else:
                self.image_label.setPixmap(QtGui.QPixmap("pbs_logo.png"))
    
    def channel_down(self):
        """
        Method to decrease the tv channel or loop, and change the image, no return value.
        """
        if self.__status:
            if self.__channel > Logic.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Logic.MAX_CHANNEL
                
            if self.__channel == 0:
                self.image_label.setPixmap(QtGui.QPixmap("nickelodeon_logo.png"))
            elif self.__channel == 1:
                self.image_label.setPixmap(QtGui.QPixmap("cartoon_network_logo.jpg"))
            elif self.__channel == 2:
                self.image_label.setPixmap(QtGui.QPixmap("disney_logo.png"))
            else:
                self.image_label.setPixmap(QtGui.QPixmap("pbs_logo.png"))
                
    
    def volume_up(self):
        """
        Method to increase the tv volume and unmute, no return value.
        """
        if self.__status:
            if self.__volume < Logic.MAX_VOLUME:
                self.__volume += 1
                self.volume_slider.setProperty("value", self.__volume)
            self.__muted = False
    
    def volume_down(self):
        """
        Method to decrease the tv volume and unmute, no return value.
        """
        if self.__status:
            if self.__volume > Logic.MIN_VOLUME:
                self.__volume -= 1
                self.volume_slider.setProperty("value", self.__volume)
            self.__muted = False
        