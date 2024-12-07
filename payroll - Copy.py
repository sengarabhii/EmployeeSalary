import datetime
import mysql.connector as c
con=c.connect(host="localhost",user="root",passwd="Sengar@123",database="payroll")
cursor=con.cursor(buffered=True)





def add():
	a=int(input("Enter employee code:"))
	if (check(a)==True):
		print("Employee aready exists\nTry Again\n")
		menu()
	else:
		b=input("Enter first name of Employee:")
		c=input("Enter last name of Employee:")
		d=input("Enter Designation:")
		e=input("Enter gender:")
		f=input("Enter date of birth:")
		g=input("Enter Date of joining:")
		h=input("Enter Mobile number:")
		i=input("Enter PAN Number:")
		j=input("Enter Bank account number:")
		k=input("Enter IFSC code:")
		l=int(input("Enter pay level:"))
		m=int(input("Enter Basic Salary:"))
		n=int(input("Enter transport allowance:"))
		o=input("Enter employee is Eligible for HRA Y/N:")
		p=input("Enter employee is eligible for NPS Y/N")
		query="insert into EMP values({},'{}','{}','{}',{},'{}','{}','{}','{}','{}','{}','{}',{},{},'{}','{}')".format(a,b,c,d,l,e,f,g,h,i,j,k,m,n,o,p)
		cursor.execute(query)
		con.commit()
		print("Employee details added successfully...")
		menu()








def check(id):
	sql="select * from EMP where ECODE={}".format(id)
	cursor.execute(sql)
	r=cursor.rowcount
	if r == 1:
		return True
	else:
		return False








def remove():
	i=int(input("Enter ecode to remove record:"))
	if (check(i)==False):
		print("Employee does not exist\ntry again\n")
		menu()
	else:
		query="delete from EMP where ECODE={}".format(i)
		cursor.execute(query)
		con.commit()
		print("Employee removed!!!")
		menu()










def display():
	query="select * from EMP"
	cursor.execute(query)
	rows=cursor.fetchall()
	for r in rows:
		print("ECODE:",r[0])
		print("ENAME:",r[1]+' '+r[2])
		print("DESIGNATION:",r[3])
		print("PAY LEVEL:",r[4])
		print("GENDER:",r[5])
		print("Date Of Birth:",r[6])
		print("Date Of Joining:",r[7])
		print("Mobile No.",r[8])
		print("Salary:",r[12])
		print("\n\n")
	menu()









def promote():
	i=int(input("Enter Ecode to promote & increase salary:"))
	if (check(i)==False):
		print("Employee does not exixt\ntry again\n")
		menu()
	else:
		print("Employee found!!!")
		query1="select * from EMP where ECODE={}".format(i)
		cursor.execute(query1)
		r=cursor.fetchone()
		print("current salary is",r[12])
		i2=int(input("Enter amount increase in salary:"))
		i4=input("Enter new designation:")
		i3=r[12]+i2
		query2="update EMP set BASIC={},DESIG='{}' where ECODE={}".format(i3,i4,i)
		cursor.execute(query2)
		con.commit()
		print("Salary updated Successfully!!!")
		print("Now designation of employee is",i,"is",i3)
		menu()














def searchone():
	i=int(input("Enter employee ecode:"))
	if (check(i)==False):
		print("Employee does not exist\ntry again\n")
		menu()
	else:
		query="select * from EMP where ECODE={}".format(i)
	cursor.execute(query)
	r=cursor.fetchone()
	print("ECODE:",r[0])
	print("ENAME:",r[1]+' '+r[2])
	print("DESIGNATION:",r[3])
	print("PAY LEVEL:",r[4])
	print("GENDER:",r[5])
	print("Date Of Birth:",r[6])
	print("Date Of Joining:",r[7])
	print("Mobile No.",r[8])
	print("Salary:",r[12])
	menu()

 	
 	 	
 
 	 	 	
 	 	 		 	 		 	 	
 	 	 	 	
 	 	 	 	 	
 	 	 	 	 	 	 	
def checksec(u):
	query="select * from EMP where FNAME='{}' ".format(u)
	cursor.execute(query)
	r=cursor.rowcount
	if r==1 or 2 or 3 or 4 or 5:
		return True
	else:
 		return False
 		
 		

 	
 	 	 	
 	
 	
def searchsec():
	i=input("Enter employee first name:")
	if (checksec(i)==False):
		print("Employee does not exist\ntry again\n")
		menu()
	else:
		query="select * from EMP where FNAME='{}'".format(i)
	cursor.execute(query)
	r=cursor.fetchone()
	print("ECODE:",r[0])
	print("ENAME:",r[1]+' '+r[2])
	print("DESIGNATION:",r[3])
	print("PAY LEVEL:",r[4])
	print("GENDER:",r[5])
	print("Date Of Birth:",r[6])
	print("Date Of Joining:",r[7])
	print("Mobile No.",r[8])
	print("Salary:",r[12])
	menu()





def DA_HRA():
	a=int(input("Enter DA%"))
	b=int(input("Enter HRA%"))
	query="insert into SETTER values({},{})".format(a,b)
	cursor.execute(query)
	con.commit()
	print("DA and HRA are fixed Successfully!!!")
	menu()







def showrates():
	query="select * from SETTER"
	cursor.execute(query)
	a=cursor.fetchall()
	b=len(a)
	c=a[b-1][0]
	d=a[b-1][1]
	print("Current DA is",c,"% and HRA is",d,"%")
	menu()








def salary_entry():
	while True:
		try:
			y = int(input("Enter the salary year (press enter for current year otherwise input new year: " + str(datetime.datetime.today().strftime('%Y'))))
		except:
			y = str(datetime.datetime.today().strftime('%Y'))
			break
	while True:
		try:
			m = int(input("Enter the salary month (press enter for current month otherwise input new month: " + str(datetime.datetime.today().strftime('%m'))))
		except:
			m = str(datetime.datetime.today().strftime('%m'))
			break
	query="select * from EMP"
	cursor.execute(query)
	a=cursor.fetchall()
	query1="select * from SETTER"
	cursor.execute(query1)
	q1=cursor.fetchall()
	q2=len(a)
	q3=q1[q2-1][0]
	q4=q1[q2-1][1]
	print("enter salary details for the " + str(m) + "/" + str(y))
	for i in range(len(a)):
		print("Employee code:" + str(a[i][0]) + "\n")
		a1=int(input("Enter no. of days worked:"))
		b=int(input("Enter other allowance (or 0):"))
		c=int(input("Enter other deductions:"))
		d=int(input("Enter income tax to be deducted:"))
		e=int(input("Enter other license fee (or 0)"))
		f=a[i][12]/30 * a1
		g=f * q3/100
		h= a[i][13] * q3/100
		j=a[i][13] * q4/100
		k=(f+g)*10/100
		l=f+g+h+j+k+b
		n=k
		o=f * 6/100
		p=c+d+e+n+k+o
		net=l-p
		query2="insert into PAY values({},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{})".format(y,m,a[i][0],a1,g,h,j,k,b,l,n,o,e,d,c,p,net)
		cursor.execute(query2)
		con.commit()
		print("Paybill entry successfully uploaded.....")
		menu1()



def show_bill():
	query="select * from PAY"
	cursor.execute(query)
	rows=cursor.fetchall()
	for r in rows:
		print("ECODE:",r[2])
		print("YEARS:",r[0])
		print("MONTHS:",r[1])
		print("NO. OF DAYS:",r[3])
		print("DA:",r[4])
		print("DATA:",r[5])
		print("HRA:",r[6])
		print("NPS_M:",r[7])
		print("OTHER_ALLW:",r[8])
		print("GROSS:",r[9])
		print("INCOME TAX:",r[10])
		print("NPS_O:",r[11])
		print("GPF:",r[12])
		print("LCFEE",r[13])
		print("ODEDUCT:",r[14])
		print("TOTAL DEDUCTION:",r[15])
		print("NET SALARY:",r[16])
		print("\n\n")
	menu1()




def menu():
	print("---------------------------->>**WELCOME BACK AGAIN**<<-----------------------")
	print("                          |Press                              |")
	print("                           ___________________________________")
	print("                          |1 to Add Employee                  |")
	print("                          |2 to Remove Employee               |")
	print("                          |3 to Promote Employee              |")
	print("                          |4 to Display Employees             |")
	print("                          |5 to Search                        |")
	print("                          |6 to fix DA and HRA  rates         |")
	print("                          |7 to show current DA and HRA rates |")
	print("                          |8 to paybill entry                 |")
	print("                          |9 to show paybill                  |")
	print("                          |10 to Exit                         |")
	print("                          _____________________________________")
	ch = int(input("Enter your Choice: "))
	print("-------------------------------------------------------------------")
	if ch == 1:
		add()
	elif ch == 2:
		remove()
	elif ch == 3:
		promote()
	elif ch == 4:
		display()
	elif ch==5:
		print("press")
		print("1 to search by ECODE")
		print("2 to search by ENAME")
		ch2=int(input("Enter your Choice:"))
		if ch2==1:
			searchone()
		elif ch2==2:
			searchsec()
		else:
			print("Invalid Choice ")
			menu()
	elif ch==6:
		DA_HRA()
	elif ch==7:
		showrates()
	elif ch==8:
		salary_entry()
	elif ch==9:
		show_bill()
	elif ch == 10:
		exit(0)
	else:
		print("Invalid Choice")
		menu()
		

										
										
						
										
		

def menu1():
	print("---------------------------->>**WELCOME**<<-----------------------")
	print("                          |Press                              |")
	print("                           ___________________________________")
	print("                          |1 to Add Employee                  |")
	print("                          |2 to Remove Employee               |")
	print("                          |3 to Promote Employee              |")
	print("                          |4 to Display Employees             |")
	print("                          |5 to Search                        |")
	print("                          |6 to fix DA and HRA  rates         |")
	print("                          |7 to show current DA and HRA rates |")
	print("                          |8 to paybill entry                 |")
	print("                          |9 to show paybill                  |")
	print("                          |10 to Exit                         |")
	print("                          _____________________________________")
	ch = int(input("Enter your Choice: "))
	print("-------------------------------------------------------------------")
	if ch == 1:
		add()
	elif ch == 2:
		remove()
	elif ch == 3:
		promote()
	elif ch == 4:
		display()
	elif ch==5:
		print("press")
		print("1 to search by ECODE")
		print("2 to search by ENAME")
		ch2=int(input("Enter your Choice:"))
		if ch2==1:
			searchone()
		elif ch2==2:
			searchsec()
		else:
			print("Invalid choice!!!")
			menu()
	elif ch==6:
		DA_HRA()
	elif ch==7:
		showrates()
	elif ch==8:
		salary_entry()
	elif ch==9:
		show_bill()
	elif ch == 10:
		exit(0)
	else:
		print("Invalid Choice")
		menu()
	
menu1()
