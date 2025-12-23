import sqlite3
con_obj=sqlite3.connect('abcd.db')
print(con_obj)
cur_obj=con_obj.cursor()
print(cur_obj)
cur_obj.execute('insert into Details values(101,"shuaib");')
cur_obj.execute('insert into Details values(102,"shazia");')
cur_obj.execute('insert into Details values(103,"shereen");')
con_obj.commit()
data=cur_obj.execute('select *from Details;')
for row in data :
    print(row)
