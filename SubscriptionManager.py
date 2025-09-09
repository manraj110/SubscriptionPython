'''A table has already been created in MySQL using command 'CREATE TABLE Subscriptions(Name_of_platform char(50), Price int, Date_of_renewal int);' in a new datatbase titles BILLMANAGER'''



d={}
b=[]



import mysql.connector
mydb=mysql.connector.connect(host='localhost',user='root',password='manager',port='3307',database='BILLMANAGER')
mycur=mydb.cursor()

def ADD():
    l1=input('Enter Subscription Platfrom (Like Netflix/Apple Music,etc):')
    l2=int(input('Enter price of subscription Per Month(in ruppess):'))
    l3=int(input('Enter date of recourrance(just date):'))
    t=(l1,l2,l3)
    s="INSERT INTO SUBSCRIPTIONS(Name_of_platform, Price, Date_of_renewal) VALUES(%s,%s,%s)"
    mycur.execute(s,t)
    mydb.commit()
    print('Subscription Added \n')
        
        
        
def VIEW():
    s="SELECT * FROM SUBSCRIPTIONS"
    mycur.execute(s)
    d=mycur.fetchall()
    return d


    
def REMOVE():
    a=VIEW()
    v=input('Which Subscription would you like to remove(Enter subscription name):')
    a1=a[0][0]
    if a[0][0]==v:
        s='DELETE FROM Subscriptions WHERE Name_of_platform = %s'
        b.append(a1)
        mycur.execute(s,b)
        mydb.commit()
        print('Deleted \n')
    else:
        print('No subscription with name mentioned above \n')




while True:
    x=input('Do you wish to Add/Remove/View Subscription or Exit:')
    if x=='Add' or x=='add':
        ADD()
    elif x=='Remove' or x=='remove':
        REMOVE()
    elif x=='View' or x=='view':
        abcd=VIEW()
        if abcd==[]:
            print('No Subscriptions Added \n')
        else:
            for i in abcd:
                print(i,end='\n')
            print('\n')
    elif x=='Exit' or x=='exit':
        print('Thank You')
        break
    else:
        print('Error Please Enter Either Add/Remove/View/Exit \n')
