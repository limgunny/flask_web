from cryptography.fernet import Fernet

key = Fernet.generate_key()
f = Fernet(key)

#(송신자가) 암호화
token = f.encrypt(b'Secret message')

# 전송
print(token)

#(수신자가) 복호화
print(f.decrypt(token))
