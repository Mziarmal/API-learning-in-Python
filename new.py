from PyQt6.QtWidgets import QApplication, QLabel, QLineEdit, QPushButton, QWidget, QVBoxLayout

import sys

class Login(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle('New GUI')
        self.setFixedSize(200,200) 
        
        self.setStyleSheet(
            'background-color: black'
            # 'color: red'
        )
        
        vbox = QVBoxLayout()
        
        self.usernameL = QLabel('Username: ', self)
        self.usernameI = QLineEdit(self)
        
        self.passL = QLabel('Password: ', self)
        self.passI = QLineEdit(self)
        
        self.loginB = QPushButton('Login')
        
        self.resultL = QLabel('', self)
        
        self.qb = 
        
        vbox.addWidget(self.usernameL)
        vbox.addWidget(self.usernameI)
        vbox.addWidget(self.passL)
        vbox.addWidget(self.passI)
        
        vbox.addWidget(self.loginB)
        vbox.addWidget(self.resultL)
        
        
        self.loginB.clicked.connect(self.login)
        self.setLayout(vbox)
        
    def login(self):
        username = self.usernameI.text()
        password = self.passI.text()
        
        
        
        if username == 'mati' and password == '123':
            self.resultL.setText('Yes, You can login')
        
        elif username == '' and password == '':
            self.resultL.setText('Empty, enter something')
            

        else:
            self.resultL.setText('No, You can not login')
                    
               
        
    
app = QApplication([])
wind = Login()
wind.show()
sys.exit(app.exec())
    