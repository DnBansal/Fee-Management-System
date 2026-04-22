import mysql.connector as con

mydb = con.connect(host = 'localhost', user = 'root')
myc=mydb.cursor()
myc.execute('show databases')
result=myc.fetchall()
print(result)

ctr = 0
if result[2][0] == "fee_structure":
    ctr+=1
print(ctr)
print('dsadssd')