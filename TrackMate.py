from time import strftime
import mysql.connector as prj

d={'calorie_tracker':[7,['SNO','Email_ID','Created_date','breakfast(g)','lunch(g)','snacks(g)','dinner(g)']],
   'entertainment_tracker':[6,['SNO','email_ID','created_date','TV(hr)','gadgets(hr)','gaming(hr)']],
   'health_history':[6,['SNO','email_ID','created_date','weight(kg)','height(cm)','bmi']],
   'hydration_tracker':[4,['SNO','email_ID','created_date','water_intake(in L)']],
   'medicine_details':[5,['SNO','email_ID','created_date','pill_name','pill_time(in 24hr)']],
   'finance_tracker':[6,['SNO','Email_ID','Created_date','salary','expenditure','savings']],
   'shopping_list':[4,['SNO','Email_ID','Created_date','item_name']],
   'task':[5,['SNO','Email_ID','Created_date','task','completed']],
   'sleep_tracker':[4,['SNO','Email_ID','Created_date','sleep_duration(in hrs)']],
   'activity_tracker':[5,['SNO','Email_ID','Created_date',"activity/hobby",'duration(in hh:mm)']]}

d2={1:"activity_tracker",2:"calorie_tracker",3:"hydration_tracker",4:"health_history",5:"medicine_details",
    6:"sleep_tracker",7:"finance_tracker",8:"task",9:"shopping_list",10:"entertainment_tracker"}

conn=prj.connect(host='localhost',username='root',passwd='root',database='project1')
if conn.is_connected():
    c=conn.cursor()
else:
    print("Check connection")

##accepting new user
def sign_up():
    try:
        print("\t"*10+"SIGN UP\n")
        print("\t"*5+"Please enter your details to Sign up.\n")
        
        while True:
            try:
                fName=mod_ip("\t"*7+"First Name:").capitalize()
                if len(fName)>30:
                    print("\n"+"\t"*5+"First Name is too long.Please Try Again!!")
                valid1=True
                for i in fName:
                    if not i.isalpha() and i not in " .":
                        valid1=False
                if valid1==False:
                    print("\n"+"\t"*5+"Sorry try again !! Invalid Name.")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
        while True:
            try:
                lName=mod_ip("\t"*7+"Last Name:").capitalize()
                if len(lName)>50:
                    print("\n"+"\t"*5+"Last Name is too long.Please Try Again!!")
                valid2=True
                for i in lName:
                    if not i.isalpha() and i not in " .":
                        valid2=False
                if valid2==False:
                    print("\n"+"\t"*5+"Sorry try again!!Invalid Name.")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
        while True:
            try:
                Email_ID=input("\t"*7+"Email-ID:").strip().lower()
                if Email_ID=="":
                    print("\n"+"\t"*5+"Sorry Try Again! Enter a Email-ID.")
                elif len(Email_ID)<11 or len(Email_ID)>125:
                    print("\n"+"\t"*5+"Sorry Try Again.Length of Email-ID should be 11-100 characters.")
                elif "@" not in Email_ID:
                    print("\n"+"\t"*5+"Sorry Try Again! Enter '@' in the Email-ID.")
                elif not Email_ID.endswith(".com"):    
                    print("\n"+"\t"*5+"Looks like you forgot '.com' !! Try Again !") 
                elif Email_ID.count("@")>1:
                    print("\n"+"\t"*5+"Sorry Try Again! More than one '@' ")
                elif Email_ID.index("@")<3 or Email_ID.index("@")>len(Email_ID)-7:
                    print("\n"+"\t"*5+"Sorry Try Again! Invalid Email-ID.")
                else:
                    isInvalid = False
                    for i in Email_ID:
                        if not i.isalnum() and i not in "@.":
                            print("\n"+"\t"*5+"Special Characters are not allowed.")
                            isInvalid = True
                            break
                    if isInvalid:
                        continue
                    valid1=False
                    for i in range(len(Email_ID)-1):
                        if Email_ID[i]==".":
                            if Email_ID[i] == Email_ID[i+1]:
                                valid1=True
                    if valid1:
                        print("\n"+"\t"*5+"Sorry Try Again, consecutive '.' is not valid.")
                    ##checking if email id already exists or not
                    c.execute("select * from user_details where email_id='{}'".format(Email_ID)) 
                    c.fetchall()
                    if c.rowcount==1:
                        print("\n"+"\t"*5+"Email ID already exists!! Enter a new Email ID.")
                    else:
                        break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        print("\n"+"\t"*5+"Password should contain lowercase,uppercase,numbers,special characters and should contain 5-8 characters only.")
        while True:
            try:
                Password=input("\t"*7+"Password:") 
                ##Password checking
                if Password=="":
                    print("\n"+"\t"*5+"Sorry Try Again! Enter a Password.")
                elif len(Password)<5 or len(Password)>8:
                    print("\n"+"\t"*5+"Password should contain 5-8 characters.")
                elif Password!="":
                    upper,lower,num,spcl=0,0,0,0
                    for i in Password:
                        if i.islower():
                            lower+=1
                        elif i.isupper():
                            upper+=1
                        elif i.isdigit():
                            num+=1
                        else:
                            spcl+=1
                    if upper==0:
                        print("\n"+"\t"*5+"Invalid Password.Password does not contain uppercase letters.")
                    elif lower==0:
                        print("\n"+"\t"*5+"Invalid Password.Password does not contain lowercase letters.")
                    elif num==0:
                        print("\n"+"\t"*5+"Invalid Password.Password does not contain numbers.")
                    elif spcl==0:
                        print("\n"+"\t"*5+"Invalid Password.Password does not contain special characters.")
                    else:
                        break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                age=mod_ip("\t"*7+"Age(14-80):")
                if int(age)<14 or int(age)>80:
                    print("\n"+"\t"*5+"Sorry Try Again!. 14-80 is the age limit to use Track Mate.")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
            
        print("")
        c.execute("insert into user_details(email_id,first_name,last_name,password,age) values('{}','{}','{}','{}',{})".format(Email_ID,fName,lName,Password,age))
        conn.commit()
        print("\n"+"\t"*9+"SIGN UP SUCCESSFUL!!")
        print("*"*156)
        return Email_ID
    except:
        print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
        print("*"*156)


##existing user
def login():
    try:
        print("\t"*10+"LOGIN\n")
        print("\t"*5+"Please enter the registered Email_ID and password:\n")
        Email_ID=mod_ip("\t"*7+"Email-ID:")
        Password=mod_ip("\t"*7+"Password:",False)
        c.execute("select * from user_details where email_id='{}'and binary password='{}'".format(Email_ID,Password))
        c.fetchall()
        if c.rowcount==0:
            print("\n"+"\t"*5+"Incorrect login credentials i.e. userHandle/email or password!")
            return None
        print("\n"+"\t"*9+"LOGIN SUCCESSFUL!!")
        print("*"*156)
        return Email_ID
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)

    
def health_history(Email_ID):
    try:
        print("\t"*10+"HEALTH HISTORY\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\t"*5+"The more you know about your body, the better you can take care of it.""\n"+"\t"*5+"Please enter the following data as per the given instructions.""\n")
        while True:
            try:
                weight=float(mod_ip("\t"*7+"Weight (35kg-120kg):"))
                if weight<35 or weight>120:
                    print("\n"+"\t"*5+"Sorry Try Again! Please check your weight in kg.Enter weight between 35kg-120kg.")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                height=float(mod_ip("\t"*7+"Height (155cm-220cm):"))
                if height<155 or height>220:
                    print("\n"+"\t"*5+"Sorry Try Again! Please check your height in cm. Enter height between 155cm-220cm.")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        bmi=round(float(weight)/(float(height)/100)**2,2)
        if bmi<=18.50:
            print("\n"+"\t"*5+"Your Body Mass Index is",bmi,".This is considered as Underweight. Focus on your food habits!!""\n")
        elif bmi>18.50 and bmi<=24.90:
            print("\n"+"\t"*5+"Your Body Mass Index is",bmi,".This is considered as Healthy weight.")
        elif bmi>=25.00 and bmi<=29.90:
            print("\n"+"\t"*5+"Your Body Mass Index is",bmi,".This is considered as Overweight. Focus on your food habits!!""\n")
        elif bmi>=30.00:
            print("\n"+"\t"*5+"Your Body Mass Index is",bmi,".This is considered as Obesity. Focus on your food habits!!")
        c.execute("insert into health_history(email_id,created_date,weight,height,bmi) values('{}','{}',{},{},{})".format(Email_ID,cdate,weight,height,bmi))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)

    

def activity_tracker(Email_ID):
    try:
        print("\t"*10+"ACTIVITY TRACKER\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"A healthy and fit body promotes good mental and physical health.So engage yourself in what you like!!""\n"+"\t"*5+
            "Enter the activity\hobby and time spent on it.")
        while True:
            try:
                print("\t"*7+"Choose your activity from the following:")
                print("")
                print("\t"*7+"1-READING""\n"+"\t"*7+"2-SPORTS""\n"+"\t"*7+"3-GARDENING""\n"+"\t"*7+"4-DANCING""\n"+"\t"*7+"5-SINGING""\n")
                choice=mod_ip("\t"*7+"Enter your choice of activity:")
                if int(choice)==1:
                    act="Reading"
                    break
                elif int(choice)==2:
                    act="Sports"
                    break
                elif int(choice)==3:
                    act="Gardening"
                    break
                elif int(choice)==4:
                    act="Dancing"
                    break
                elif int(choice)==5:
                    act="Singing"
                    break
                else:
                    print("\n"+"\t"*5+"Invalid Choice!!")
                    print("*"*156)
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                print("\n"+"\t"*5+"Choose duration of time within 1hr-3hr")
                h=mod_ip("\t"*7+"Hours:")
                if int(h)<1 or int(h)>3:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                else: 
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                m=mod_ip("\t"*7+"Minutes:")
                if int(m)<0 or int(m)>59:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h)==int(m)==0:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156) 
                elif int(h)==3 and int(m)>0:
                    print("\n"+"\t"*5+"Maximum time limit is 3hr")
                    print("*"*156) 
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        t=str(int(h))+":"+str(int(m))
        c.execute("insert into activity_tracker(email_id,created_date,activity,duration) values('{}','{}','{}','{}')".format(Email_ID,cdate,act,t))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)



def medicine_details(Email_ID):
    try:
        print("\t"*10+"MEDICINE DETAILS\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Dont forget to take your pills!!""\n"+"\t"*5+"Enter the medicine name and the time when you eat it.")
        while True:
            try:
                print("\t"*7+"Choose your medicine from the following:")
                print("")
                print("\t"*7+"1-VITAMINS""\n"+"\t"*7+"2-INSULIN""\n"+"\t"*7+"3-STATINS""\n")
                choice=mod_ip("\t"*7+"Enter your choice of medicine:")
                if int(choice)==1:
                    pill_name="Vitamins"
                    break
                elif int(choice)==2:
                    pill_name="Insulin"
                    break
                elif int(choice)==3:
                    pill_name="Statins"
                    break
                else:
                    print("\n"+"\t"*5+"Invalid Choice!!")
                    print("*"*156)
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                print("\n"+"\t"*5+"Please enter the time at which the medicine is consumed.Time is in 24hr format.")
                h=mod_ip("\t"*7+"Hours:")
                if int(h)<8 or int(h)>22:
                    print("\n"+"\t"*5+"Invalid time frame!! Choose between 8:00 to 22:00.")
                    print("*"*156)
                else: 
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                m=mod_ip("\t"*7+"Minutes:")
                if int(m)<0 or int(m)>59:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h)==22 and int(m)>0:
                    print("\n"+"\t"*5+"Maximum time limit is 22:00.")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        pill_t=str(int(h))+":"+str(int(m))
        c.execute("insert into medicine_details(email_id,created_date,pill_name,pill_time) values('{}','{}','{}','{}')".format(Email_ID,cdate,pill_name,pill_t))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)


def task(Email_ID):
    try:
        print("\t"*10+"TASK\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Track your pending tasks!")
        c.execute("select age from user_details where email_id='{}'".format(Email_ID))
        r=c.fetchall()
        if r[0][0]>=50:
            while True:
                try:
                    print("\t"*7+"Choose a task from the following:")
                    print("")
                    print("\t"*7+"1-GENERAL ACTIVITIES""\n"+"\t"*7+"2-HOUSEHOLD CHORES""\n")
                    choice1=mod_ip("\t"*7+"Enter your choice:")
                    if int(choice1)==1:
                        task="General Activities"
                        break
                    elif int(choice1)==2:
                        task="Household Chores"
                        break
                    else:
                        print("\n"+"\t"*5+"Invalid Choice!!")
                        print("*"*156)
                except:
                    print("\n"+"\t"*5+"Please Try Again!!")
                    print("*"*156)
        else:
            while True:
                try:
                    print("\t"*7+"Choose a task from the following:")
                    print("")
                    print("\t"*7+"1-HOMEWORK""\n"+"\t"*7+"2-PROJECT""\n"+"\t"*7+"3-PAYMENT""\n"+"\t"*7+"4-HOUSEHOLD CHORES""\n")
                    choice=mod_ip("\t"*7+"Enter your choice:")
                    if int(choice)==1:
                        task="Homework"
                        break
                    elif int(choice)==2:
                        task="Project"
                        break
                    elif int(choice)==3:
                        task="Payment"
                        break
                    elif int(choice)==4:
                        task="Household chores"
                        break
                    else:
                        print("\n"+"\t"*5+"Invalid Choice!!")
                        print("*"*156)
                except:
                    print("\n"+"\t"*5+"Please Try Again!!")
                    print("*"*156)
        while True:
            try:
                complt=input("\t"*7+"Enter YES if completed or else NO:").strip()
                 ###Checking if user has entered as per the format
                if complt=="":
                    print("\n"+"\t"*5+"Sorry Try Again! Please enter YES if completed or else NO.")
                elif complt!="YES"and complt!="NO":                                                 
                    print("\n"+"\t"*5+"Sorry Try Again! Please enter as per the format given(YES or NO).")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        c.execute("insert into task(email_id,created_date,task,is_completed) values('{}','{}','{}','{}')".format(Email_ID,cdate,task,complt))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)

def entertainment_tracker(Email_ID):
    try:
        print("\t"*10+"ENTERTAINMENT TRACKER\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Looks like you spent too muuch time on gadgets!""\n"+"\t"*5+"Let's take a step to track your usage!!""\n"+"\t"*5+
            "Enter time spent on each of the following as per the given format:")
        while True:
            try:
                print("\n"+"\t"*5+"Choose duration of time spent on tv within 0hr-3hr.")
                h1=mod_ip("\t"*7+"Hours:")
                if int(h1)<0 or int(h1)>3:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                else: 
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                m1=mod_ip("\t"*7+"Minutes:")
                if int(m1)<0 or int(m1)>59:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h1)==int(m1)==0:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h1)==3 and int(m1)>0:
                    print("\n"+"\t"*5+"Maximum time limit is 3hrs.")
                    print("*"*156)
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        t_tv=str(int(h1))+":"+str(int(m1))
        while True:
            try:
                print("\n"+"\t"*5+"Choose duration of time spent on gadgets within 0hr-8hr.")
                h2=mod_ip("\t"*7+"Hours:")
                if int(h2)<0 or int(h2)>8:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                else: 
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                m2=mod_ip("\t"*7+"Minutes:")
                if int(m2)<0 or int(m2)>59:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h2)==int(m2)==0:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h2)==8 and int(m2)>0:
                    print("\n"+"\t"*5+"Maximum time limit is 8hrs.")
                    print("*"*156)
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        t_gadgets=str(int(h2))+":"+str(int(m2))
        while True:
            try:
                print("\n"+"\t"*5+"Choose duration of time spent on gaming within 0hr-8hr.")
                h3=mod_ip("\t"*7+"Hours:")
                if int(h3)<0 or int(h3)>8:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                else: 
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                m3=mod_ip("\t"*7+"Minutes:")
                if int(m3)<0 or int(m3)>59:
                    print("\n"+"\t"*5+"Invalid time frame!!")
                    print("*"*156)
                elif int(h3)==int(m3)==0:
                    print("\n"+"\t"*5+"Invalid time frame!!") 
                    print("*"*156)  
                elif int(h3)==8 and int(m3)>0:
                    print("\n"+"\t"*5+"Maximum time limit is 8hrs.")
                    print("*"*156)    
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        t_gaming=str(int(h3))+":"+str(int(m3))
        c.execute("insert into entertainment_tracker(email_id,created_date,time_on_tv,time_on_gadgets,time_on_gaming) values('{}','{}','{}','{}','{}')".format(Email_ID,cdate,t_tv,t_gadgets,t_gaming))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)
         

def shopping_list(Email_ID):
    try:
        print("\t"*10+"SHOPPING LIST\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Keep a track of things that you always miss to buy!""\n")
        while True:
            try:
                print("\t"*5+"Choose a item from the following:")
                print("")
                print("\t"*7+"1-GROCERY""\n"+"\t"*7+"2-STATIONARY""\n"+"\t"*7+"3-MEDICINES""\n")
                choice=mod_ip("\t"*7+"Enter your choice:")
                if int(choice)==1:
                    itname="Grocery"
                    break
                elif int(choice)==2:
                    itname="Stationary"
                    break
                elif int(choice)==3:
                    itname="Medicines"
                    break
                else:
                    print("\n"+"\t"*5+"Invalid Choice!!")
                    print("*"*156) 
            except:
                print("\n"+"\t"*5+"Please Try Again!!")  
                print("*"*156)
                
        c.execute("insert into shopping_list(email_id,created_date,item_name) values('{}','{}','{}')".format(Email_ID,cdate,itname))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)
         


def finance_tracker(Email_ID):
    try:
        print("\t"*10+"FINANCE TRACKER\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Keep a track of your finances""\n"+"\t"*5+"Enter the following data.")
        while True:
            try:
                sal=mod_ip("\t"*7+"Salary(monthly):")
                if float(sal)<15000 or float(sal)>100000:
                    print("\n"+"\t"*5+"Sorry Try Again! Enter a salary within 15000Rs-100000Rs.""\n")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                exp=mod_ip("\t"*7+"Expenditure(1000Rs-100000Rs monthly):")
                if float(exp)<1000 or float(exp)>100000:
                    print("\n"+"\t"*5+"Sorry Try Again! Enter a salary within 1000Rs-100000Rs.""\n")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        if float(exp)==float(sal): 
            print("\n"+"\t"*5+"Your salary and expenditure are the same.Control your expenses.""\n")
            print("\t"*10+"You have no savings this month")
            savings=0
        elif float(sal)>float(exp):
            savings=int(sal)-int(exp)
            print("\t"*10+"You have rupees",savings,"savings this month""\n")
        elif float(sal)<float(exp):
            print("\n"+"\t"*5+"Your expenditure is greater than your salary.Control your expenses.""\n")
            print("\t"*9+"You have no savings this month.""\n")
            savings=0
        c.execute("insert into finance_tracker(email_id,created_date,salary,expenditure,savings) values('{}','{}',{},'{}','{}')".format(Email_ID,cdate,sal,exp,savings))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)
         

def hydration_tracker(Email_ID):
    try:
        print("\t"*10+"HYDRATION TRACKER\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Water is essential to our life, drinking enough and right quantity of water is vital for our health.""\n"+"\t"*5+
            "Track your hydration by entering the following.")
        while True:
            try:
                w_consumed=mod_ip("\t"*7+"Water Consumed(between 1L-5L):")
                if float( w_consumed)<1 or float( w_consumed)>5:
                    print("\n"+"\t"*5+"Sorry Try Again! Average water consumed is 1L-5L.""\n")
                else:
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        c.execute("insert into hydration_tracker(email_id,created_date,water_consumed) values('{}','{}','{}')".format(Email_ID,cdate,w_consumed))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)


def sleep_tracker(Email_ID):
    try:
        print("\t"*10+"SLEEP TRACKER\n")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        print("\n"+"\t"*5+"Good sleep improves your brain performance, mood, and health.""\n"+"\t"*5+"Track your sleep schedule by entering the following.")
        while True:
            try:
                print("\n"+"\t"*5+"Please enter the duration of your sleep cycle(1hr-15hr).")
                h=mod_ip("\t"*7+"Hours:")
                if int(h)<1 or int(h)>15:
                    print("\n"+"\t"*5+"Sorry Try Again! Select your sleep schedule between 1hr-15hr.")
                elif int(h)>=1 and int(h)<=5:
                    print("\n"+"\t"*5+"You are getting poor sleep.Please focus on your sleep cycle.")
                    dur=int(h)
                    break
                elif int(h)>=10 and int(h)<=15:
                    print("\n"+"\t"*5+"You are sleeping too much.Please focus on your sleep cycle.")
                    dur=int(h)
                    break
                else: 
                    dur=int(h)
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        c.execute("insert into sleep_tracker(email_id,created_date,sleep_duration) values('{}','{}','{}')".format(Email_ID,cdate,dur))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
        print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
        print("*"*156)


def calorie_tracker(Email_ID):
    try:
        print("\t"*10+"CALORIE TRACKER\n")
        print("\n"+"\t"*5+"Counting calories can help you lose weight by bringing awareness to what you eat each day.""\n"+"\t"*5+"Please enter the calories consumed.")
        cdate=strftime('%Y-%m-%d %H:%M:%S')
        while True:
            try:
                c1=mod_ip("\t"*7+"Calories consumed for breakfast(between 300-2000):")
                if float(c1)<300 or float(c1)>2000:
                    print("\n"+"\t"*5+"Sorry Try Again! Please enter a value between 300-2000.""\n")
                elif float(c1)>=800 and float(c1)<=2000:
                    print("\n"+"\t"*5+"You are consuming high calories. Control your food habits.""\n")
                    bf=float(c1)
                    break
                else:
                    bf=float(c1)
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:
                c2=mod_ip("\t"*7+"Calories consumed for lunch(between 500-2000):")
                if float(c2)<500 or float(c2)>2000:
                    print("\n"+"\t"*5+"Sorry Try Again! Please enter a value between 500-2000.""\n")
                elif float(c2)>=900 and float(c2)<=2000:
                    print("\n"+"\t"*5+"You are consuming high calories. Control your food habits.""\n")
                    lunch=float(c2)
                    break
                else:
                    lunch=float(c2)
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        while True:
            try:        
                c3=mod_ip("\t"*7+"Calories consumed for snacks(between 150-2000):")
                if float(c3)<150 or float(c3)>2000:
                    print("\n"+"\t"*5+"Sorry Try Again! Please enter a value between 150-2000.""\n")
                elif float(c3)>=350 and float(c3)<=2000:
                    print("\n"+"\t"*5+"You are consuming high calories. Control your food habits.""\n")
                    snack=float(c3)
                    break
                else:
                    snack=float(c3)
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
            
        while True: 
            try:   
                c4=mod_ip("\t"*7+"Calories consumed for dinner(between 500-2000):")
                if float(c4)<500 or float(c4)>2000:
                    print("\n"+"\t"*5+"Sorry Try Again! Please enter a value between 500-2000.""\n")
                elif float(c4)>=900 and float(c4)<=2000:
                    print("\n"+"\t"*5+"You are consuming high calories. Control your food habits.""\n")
                    dinner=float(c4)
                    break
                else:
                    dinner=float(c4)
                    break
            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
        c.execute("insert into calorie_tracker(email_id,created_date,breakfast,lunch,snacks,dinner) values('{}','{}','{}','{}','{}','{}')".format(Email_ID,cdate,bf,lunch,snack,dinner))
        conn.commit()
        print("\n"+"\t"*9+"DETAILS SUCCESSFULLY ADDED!!")
        print("*"*156)
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)

## checking of input values if it is blank
def mod_ip(var,strip=True):
    try:
        while True:
            val=input(var)
            if val!="":
                if strip==False:
                    return val
                else:
                    return val.strip()
            else:
                print("\n"+"\t"*5+"Sorry Try Again!!!")
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)        


def display(tablename,Email_ID):
    try:
        print("\t"*9+"RECORDS\n")
        c.execute("select * from {} where email_id='{}'".format(tablename,Email_ID))
        r=c.fetchall()
        if c.rowcount==0:
            print("\n"+"\t"*5+"No records found")
            print("*"*156)
        else:
            result = ""
            for j in d[tablename][1]:
                result += " {:^25} "
            print(result.format(*d[tablename][1]))
            for i in r:
                print("")
                result = ""
                for k  in range (d[tablename][0]):
                    if "date" in d[tablename][1][k]:
                        result += "    {}    "
                    elif "(hr)" in d[tablename][1][k] or "hh" in d[tablename][1][k] or "time" in d[tablename][1][k]:
                        result += "          {}           "
                    else:
                        result += " {:^25} "
                print(result.format(*i))
            print("")
            print("*"*156)
        return c.rowcount>0
    except:
         print("\n"+"\t"*5+"Some error has occured.Please Try Again!!")
         print("*"*156)
         return False
         
         



def delspecific_rec(Email_ID):
        while True:
            try:
                print("\t"*10+"DELETE SPECIFIC RECORD\n")
                print("\t"*5+"Choose the table to delete a particular record.\n")
                print("\t"*7+"1-Activity Tracker""\n"+"\t"*7+"2-Calorie Tracker""\n"+"\t"*7+"3-Hydration Tracker""\n"+"\t"*7+"4-Health History""\n"+"\t"*7+"5-Medicine Details")
                print("\t"*7+"6-Sleep Tracker""\n"+"\t"*7+"7-Finance Tracker""\n"+"\t"*7+"8-Tasks""\n"+"\t"*7+"9-Shopping List""\n"+"\t"*7+"10-Entertainment Tracker""\n"+
                    "\t"*7+"11-Exit\n")
                table=mod_ip("\t"*7+"Enter table number: ")
                print("*"*156)
                if table.isdigit():
                    if int(table)<1 or int(table)>11:
                        print("\n"+"\t"*5+"Invalid choice.Try Again!!")
                        print("*"*156)
                        continue
                    elif int(table)==11:
                        print("*"*156)
                        break
                else:
                    print("\n"+"\t"*5+"Invalid choice!!!")
                    print("*"*156)
                    continue

                if display(d2[int(table)], Email_ID):
                    while True:
                        print("")
                        print("")
                        serial_no=mod_ip("\t"*7+"Enter the serial number to be deleted and enter (#) to exit : ")
                        print()
                        if serial_no.isdigit() and int(serial_no) > 0:
                            c.execute("delete from {} where SNO={} and email_id='{}'".format(d2[int(table)],serial_no,Email_ID))
                            conn.commit()
                            if c.rowcount==0:
                                print("\n"+"\t"*9+"NO RECORD DELETED")
                                print("*"*156)
                            else:
                                print("\n"+"\t"*9+"SUCESSFULLY DELETED!!")
                                print("*"*156)
                            break
                        elif serial_no == "#":
                            break
                        else:
                            print("\n"+"\t"*10+"Please Try Again!!")
                            print("*"*156)
            except:
                print("\n"+"\t"*10+"Please Try Again!!")
                print("*"*156)



def del_rec():
        while True:
            try:
                print("\t"*10+"DELETE RECORD\n")
                print("\t"*5+"Choose the table to delete all the record.\n")
                print("\t"*7+"1-Activity Tracker""\n"+"\t"*7+"2-Calorie Tracker""\n"+"\t"*7+"3-Hydration Tracker""\n"+"\t"*7+"4-Health History""\n"+"\t"*7+"5-Medicine Details")
                print("\t"*7+"6-Sleep Tracker""\n"+"\t"*7+"7-Finance Tracker""\n"+"\t"*7+"8-Tasks""\n"+"\t"*7+"9-Shopping List""\n"+"\t"*7+
                    "10-Entertainment Tracker""\n"+"\t"*7+"11-Exit\n")
                table=mod_ip("\t"*7+"Enter table number: ")
                if int(table)>11:
                    print("\n"+"\t"*5+"Invalid choice.Try Again!!")
                    print("*"*156)
                    continue
                elif int(table)==11:
                    print("*"*156)
                    break
                
                print()
                if display(d2[int(table)], Email_ID):
                
                    c.execute("delete from {} where email_id='{}'".format(d2[int(table)],Email_ID))
                    conn.commit()
                    if c.rowcount==0:
                        print("\n"+"\t"*11+"NO RECORD DELETED")
                        print("*"*156)
                    else:
                        print("\n"+"\t"*9+"SUCESSFULLY DELETED!!")
                        print("*"*156)

            except:
                print("\n"+"\t"*5+"Please Try Again!!")
                print("*"*156)
    

def choices(Email_ID):
    while True:
        try:
            print("\n"+"\t"*9+"CHOICES")
            print("\t"*7+"1-Activity Tracker""\n"+"\t"*7+
                "2-Calorie Tracker""\n"+"\t"*7+"3-Hydration Tracker""\n"+"\t"*7+"4-Health History""\n"+"\t"*7+"5-Medicine Details")
            print("\t"*7+"6-Sleep Tracker""\n"+"\t"*7+"7-Finance Tracker""\n"+"\t"*7+"8-Tasks""\n"+"\t"*7+"9-Shopping List""\n"+"\t"*7+
                "10-Entertainment Tracker""\n"+"\t"*7+"11-View Records Stored""\n"+"\t"*7+"12-Delete Specific Record""\n"+"\t"*7+
                "13-Delete All Records""\n"+"\t"*7+"14-Exit\n")
            ch=input("\t"*5+"Please enter your choice from the above given choices:")
            print("*"*156)
            if int(ch)>=1 and int(ch)<=14:
                if int(ch)==1:
                    activity_tracker(Email_ID)
                elif int(ch)==2:
                    calorie_tracker(Email_ID)
                elif int(ch)==3:
                    hydration_tracker(Email_ID)
                elif int(ch)==4:
                    health_history(Email_ID)
                elif int(ch)==5:
                    medicine_details(Email_ID)
                elif int(ch)==6:
                    sleep_tracker(Email_ID)
                elif int(ch)==7:
                    finance_tracker(Email_ID)
                elif int(ch)==8:
                    task(Email_ID)
                elif int(ch)==9:
                    shopping_list(Email_ID)
                elif int(ch)==10:
                    entertainment_tracker(Email_ID)
                elif int(ch)==11:
                    while True:
                        try:
                            print("")
                            print("\t"*5+"Please choose one of the options from below to see previous records.")
                            print("\t"*7+"1-Activity Tracker""\n"+"\t"*7+"2-Calorie Tracker""\n"+"\t"*7+"3-Hydration Tracker""\n"+"\t"*7+"4-Health History""\n"+"\t"*7+
                                "5-Medicine Details")
                            print("\t"*7+"6-Sleep Tracker""\n"+"\t"*7+"7-Finance Tracker""\n"+"\t"*7+"8-Tasks""\n"+"\t"*7+"9-Shopping List""\n"+"\t"*7+
                                "10-Entertainment Tracker""\n"+"\t"*7+"11-Exit\n")
                            b=input("\t"*5+"Enter your choice:")
                            print("*"*156)
                            if int(b)>=1 and int(b)<=11:
                                if int(b)==1:
                                    display('activity_tracker',Email_ID)
                                elif int(b)==2:
                                    display('calorie_tracker',Email_ID)
                                elif int(b)==3:
                                    display('hydration_tracker',Email_ID)
                                elif int(b)==4:
                                    display('health_history',Email_ID)
                                elif int(b)==5:
                                    display('medicine_details',Email_ID)
                                elif int(b)==6:
                                    display('sleep_tracker',Email_ID)
                                elif int(b)==7:
                                    display("finance_tracker",Email_ID)
                                elif int(b)==8:
                                    display("task",Email_ID)
                                elif int(b)==9:
                                    display("shopping_list",Email_ID)
                                elif int(b)==10:
                                    display("entertainment_tracker",Email_ID)
                                elif int(b)==11:
                                    break
                            else:
                                print("\n"+"\t"*5+"Invalid Choice.Please Try Again!!\n")
                                print("*"*156)
                        except:
                            print("\n"+"\t"*5+"Please Try Again!!")
                            print("*"*156)
                elif int(ch)==12:
                        delspecific_rec(Email_ID)
                elif int(ch)==13:
                        del_rec()
                elif int(ch)==14:
                    return
            else:
                print("\n"+"\t"*5+"Invalid Choice.Please try again!!")
                print("*"*156)
            
        except:
            print("\n"+"\t"*5+"Please Try Again!!")
            print("*"*156)
            

while True:
    try:
        print("*"*156)
        print("\t"*7+"Welcome to Track Mate!!""\n"+"\t"*5+"LOST? Let us guide you! Get back on track with TRACK MATE!!")
        print("\t"*7+"\n"+"\t"*6+"Choose an option from the following:"+"\n"+"\t"*7+"1-Sign Up""\n"+"\t"*7+"2-Login""\n"+"\t"*7+"3-Exit\n")
        a=input("\t"*5+"Please enter your choice:")
        if int(a)>=1 and int(a)<=3:
            print("\n")
            print("*"*156)
            if int(a)==1:
                Email_ID=sign_up()
                if Email_ID!=None:
                    choices(Email_ID)
            elif int(a)==2:
                Email_ID= login()
                if Email_ID!=None:
                    choices(Email_ID)
            elif int(a)==3:
                print("\n"+"\t"*5+"THANK YOU FOR USING TRACK MATE.WE APPRECIATE YOUR USAGE!""\n"+"\t"*5+"PLEASE SHARE YOUR VALUABLE FEEDBACK AT trackmate@gmail.com")
                print("*"*156)
                break
        else:
            print("\t"*5+"Invalid Choice.Please try again!!")
            print("*"*156)
    except:
        print("\n"+"\t"*5+"Please Try Again!!")