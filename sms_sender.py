from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QLabel, QPushButton
import sys
import requests

class SMSSender(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle('SMS Sender application')
        # self.setGeometry(300, 300, 400, 200)
        self.setFixedSize(300,300)
        
        # create UI elements
        self.phone_input = QLineEdit(self)
        self.phone_input.setPlaceholderText('Enter phone number')
        
        self.message_input = QLineEdit(self)
        self.message_input.setPlaceholderText('Enter any message')
        
        self.send_btn = QPushButton('Send SMS')
        
        self.respose_label = QLabel('', self)
        
        # Set layout
        layout = QVBoxLayout()
        
        layout.addWidget(self.phone_input)
        layout.addWidget(self.message_input)
        layout.addWidget(self.send_btn)
        layout.addWidget(self.respose_label)
        
        self.setLayout(layout)

        self.send_btn.clicked.connect(self.send_sms)
        
    def send_sms(self):
        phone = self.phone_input.text()
        message = self.message_input.text()
        
        if self.validate_phone(phone) and self.validate_message(message):
            status, response = self.send_online(phone, message)
            self.respose_label.setText(response)
            
        else:
            self.respose_label.setText('Invalid phone number or message!')
            
    
    def validate_phone(self, phone):
        return phone.startswith('07') and len(phone) == 10
    
    def validate_message(self, message):
        return message != '' and len(message) <= 160
    
    def send_online(self, phone, message):
        url = "https://jsonplaceholder.typicode.com/posts"
        
        payload = {
            'phone': phone,
            'message':message
        }
    
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 201:
                return True, 'SMS sent successfully'
            else:
                return False, 'Failed to send SMS'
        except Exception as e:
            return False, str(e)
        
        
if __name__ == '__main__':
    app = QApplication([])
    window = SMSSender()
    window.show()
    sys.exit(app.exec())