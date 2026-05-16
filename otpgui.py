from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QLabel, QPushButton
import sys
from random import randint

class OTPService(QWidget):
    def __init__(self):
        self.current_otp = None
        super().__init__()
        self.setWindowTitle('OTP service')
        self.setGeometry(300,400,400,300)

        self.username = QLineEdit(self)
        self.username.setPlaceholderText('Enter username')
        
        self.password = QLineEdit(self)
        self.password.setPlaceholderText('Enter password')
        
        self.give_otp = QLineEdit(self)
        self.give_otp.setPlaceholderText('Give otp here')
        
        
        self.login_btn = QPushButton('Login')
        
        self.otp_label = QLabel('', self)
        
        vbox = QVBoxLayout()
        
        self.login_btn.clicked.connect(self.login)
        
        vbox.addWidget(self.username)
        vbox.addWidget(self.password)
        vbox.addWidget(self.give_otp)
        vbox.addWidget(self.login_btn)
        vbox.addWidget(self.otp_label)
        
        
        self.setLayout(vbox)
        
    def login(self, username, password):
        username = self.username.text()
        password = self.password.text()
        if username == 'mati' and password == '123':
            otp = self.generate_otp()
            self.send_otp(self.phone,otp)
            # print(send_to_phone)
            if self.give_otp == self.current_otp:
                self.otp_label.setText('Yes, you can login')
                
            else:
                self.otp_label.setText('No, you can not login')

                
        else:
            self.otp_label.setText('Invalid username and password')           
            
    def generate_otp(self):
        self.current_otp = randint(100000,999999)
        return self.current_otp
    
    def send_otp(self,phone, otp):
        otp = self.generate_otp() # six character otp store in otp 
        self.otp_label.setText(f'{otp} sent to {phone}')
            

        
if __name__ == '__main__':
    app = QApplication([])
    window = OTPService()
    window.show()
    sys.exit(app.exec())