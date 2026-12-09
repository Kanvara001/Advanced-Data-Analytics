import requests

# เรียก API แบบพื้นฐาน
response = requests.get("https://jsonplaceholder.typicode.com/users")

# ตรวจสอบผลลัพธ์
# print(response.status_code) 
# print(response.headers)    
data = response.json()       
# print(type(data))          
print(data[0])                