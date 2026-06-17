import mysql.connector as s
mycon=s.connect(host= "localhost", user= "root" , passwd= "1626", database="BOOKSTORE")
cu=mycon.cursor

def createtable_book_rec():
    mycon=s.connect(host= "localhost", user= "root" , passwd= "1626", database="BOOKSTORE")
    cu=mycon.cursor
    s1="create table BOOKREC(BookSno int primary key,Name varchar(40),Author varchar(50),Year char(4),Publisher varchar(30),isbn varchar(10),Shelf varchar(35),Keywords varcahr(10)"
    cu.execute(s1)
    print("BOOKREC table created")
    ask=input("Do you wanna add records to the table?:")
    while ask in ('YES','Yes','yes'):
        sno=int(input("Enter serial no.:"))
        name=input("Enter the name of the book:")
        auth=input("Enter the name of the author:")
        y=input("Enter the year of publication:")
        publisher=input("Enter the name of the publisher:")
        isbn=int(input("Enter the ISBN number:"))
        shelf=input("Enter the shelf location:")
        kw=input("Enter keyword of the book:")
        cu.execute("insert into BOOKREC values({},'{}','{}','{}','{}',{},'{}','{}')".format(sno,name,author,y,publisher,isbn,shelf,kw))
        print("Record successfully added")
        mycon.commit()
        ask2=input("Do you want to add another record?:")
        if ask2 in ('NO','no','No'):
            break
        
def createtable_author():
    mycon=s.connect(host= "localhost", user= "root" , passwd= "1626", database="BOOKSTORE")
    cu=mycon.cursor
    s2="create table AUTHOR(AuthorSno int primary key,PenName varchar(20),AID char(9),FirstName varchar(15),LastName varchar(15),Nationality varcahr(12),OfficialSite varchar(50))"
    cu.execute(s2)
    print("AUTHOR table created")
    ask=input("Do you wanna add records to the table?:")
    while ask in ('YES','Yes','yes'):
        asno=int(input("Enter serial no:"))
        pname=input("Enter the Pen Name of the author:")
        aid=input("Enter the ID of the author:")
        fnmae=input("Enter the first name of the author:")
        lname=input("Enter the last name of the author:")
        na=input("Enter the nationality of the author:")
        ow=input("Enter the official website link of the auhtor:")
        cu.execute("insert into AUTHOR values({},'{}','{}','{}','{}','{}','{}','{}')".format(asno,pname,aid,fname,lname,na,ow))
        print("Record successfully added")
        mycon.commit()
        ask2=input("Do you want to add another record?:")
        if ask2 in ('NO','no','No'):
            break

def displaying():
    mycon=s.connect(host="localhost",user="root",passwd="1234",database="ncert")
    cu=mycon.cursor()
    cu.execute("select * from BOOKREC")
    recs=cu.fetchall()
    print(recs)
    cu.execute("select * from AUTHOR")
    recx=cu.fetchall()
    print(recx)

def searching():
    mycon=s.connect(host= "localhost", user= "root" , passwd= "1626", database="BOOKSTORE")
    cu=mycon.cursor
    print('''
             You want to search about---
             1.Search about book
             2.Search about author
          ''')
    a=int(input("Enter your choice:"))
    if a==1:
        print('''
                 Search about the book by:
                 1. Name
                 2. ISBN code
                 3. Keywords
                 4. Shelf location
                 5. Year of publishing
              ''')
        s=int(input("Enter your choice:"))
        if s==1:
            name=input("Enter the name of the book:")
            cu.execute("select * from BOOKREC where Name='{}'".format(name))
        elif s==2:
            code=input("Enter the ISBN code of the book:")
            cu.execute("select * from BOOKREC where isbn='{}'".format(code))
        elif s==3:
            kw=input("Enter a keyword for the book:")
            cu.execute("select * from BOOKREC where Keywords='{}'".format(kw))
        elif s==4:
            sl=input("Enter the shelf location:")
            cu.execute("select * from BOOKREC where Shelf='{}'".format(sl))
        elif s==5:
            y=input("Enter the year of publishing:")
            cu.execute("select * from BOOKREC where Year='{}'".format(y))
        else:
            print("Please enter your choice from the options provided only.")
        
    elif a==2:
        print('''
                 Search about the author by:
                 1. Pen name
                 2. Author ID
                 3. Last name
                 4. Nationality
              ''')
        w=int(input("Enter your choice:"))
        if w==1:
            pn=input("Enter the Pen name:")
            cu.execute("select * from AUTHOR where PenName='{}'".format(pn))
        elif w==2:
            aid=input("Enter the author id:")
            cu.execute("select * from AUTHOR where AID='{}'".format(aid))
        elif w==3:
            ln=input("Enter the last name of the author:")
            cu.execute("select * from AUTHOR where LastName='{}'".format(ln))
        elif w==4:
            n=input("Enter the nationality of the author:")
            cu.execute("select * from AUTHOR where Nationality='{}'".format(n))
        else:
            print("Please enter your choice from the options provided only.")
    else:
        print("You can search either about the book or about the author.")


def updating():
    mycon=s.connect(host= "localhost", user= "root" , passwd= "1626", database="BOOKSTORE")
    cu=mycon.cursor
    print('''
             You want to update -
             1.BOOK RECORDS
             2.AUTHOR RECORDS
          ''')
    ch=int(input("Enter your choice:"))
    if ch==1:
        print('''
                 1. Update shelf location
                 2. Update Keywords
              ''')
        ch1=int(input("Enter choice:"))
        ch2=input("Enter the book name:")
        if ch1==1:
            c=input("Enter the new shelf location:")
            cu.execute("update BOOKREC set Shelf='{}' where Name='{}'".format(c,ch2))
        elif ch1==2:
            k=input("Enter the keyword you want to set:")
            cu.execute("update BOOKREC set Keywords='{}' where Name='{}'".format(k,ch2))
        else:
            print("Only the above choices are available")
        mycon.commit()
    elif ch==2:
        print('''
                 1. Update author's pen name
                 2. Update author's id
                 3. Update author's nationality
                 4. Update author's official site
              ''')
        y=int(input("Enter your choice:"))
        ln=input("Enter the last name of the author:")
        if y==1:
           pn=input("Enter the new pen name for the auhtor:")
           cu.execute("update AUTHOR set PenName='{}' where LastName='{}'".format(pn,ln))
        elif y==2:
            aid=input("Enter the new authro id:")
            cu.execute("update AUTHOR set AID='{}' where LastName='{}'".format(aid,ln))
        elif y==3:
            nt=input("Enter new nationality of the author:")
            cu.execute("update AUTHOR set Nationality='{}' where LastName='{}'".format(nt,ln))
        elif y==4:
            ofs=input("Enter the new official site of the author:")
            cu.execute("update AUTHOR set OfficialSite='{}' where LastName='{}'".format(ofs,ln))
        else:
            print("Only the above choices are available")
        mycon.commit()
    else:
        print("Please enter from above choices only")

def deleting():
    mycon=s.connect(host= "localhost", user= "root" , passwd= "1626", database="BOOKSTORE")
    cu=mycon.cursor
    print('''
             Delete from -
             1. Book Records
             2. Auhtor Records
          ''')
    ch=int(input("Enter choice:"))
    if ch==1:
        sno=int(input("Enter the serial no. of the record you want to delete:"))
        cu.execute("delete from BOOKREC where BookSno={}".format(sno))
        mycon.commit()
    elif ch==2:
        sno=int(input("Enter the serial no. of the record you want to delete:"))
        cu.execute("delete from AUTHOR where AuthorSno={}".format(sno))
        mycon.commit()
    else:
        print("Please enter from above choices only")

             
            
    

print('''
          THIS IS BOOK INVENTORY SYSTEM-
      ''')
while True:
    print('''
              -----MAIN MENU-----
              1.Create the table and insert records
              2.Display the records
              3.Search any record
              4.Update record
              5.Delete record
          ''')
    ask=int(input("Enter your choice:"))
    if ask==1:
        createtable_book_rec()
        createtable_author()
    elif ask==2:
        displaying()
    elif ask==3:
        searching()
    elif ask==4:
        updating()
    elif ask==5:
        deleting()
    else:
        print('''
                 Option choice did not match
                 Please enter your choice from the displayed option numbers to proceed
              ''')
    ask1=input("Do you wanna choose again?:")
    if ask1 in ('NO','no','No'):
              print("THANKYOU FOR VISITING!")
              break
            
              


        
    
            
                   
        
        
        
