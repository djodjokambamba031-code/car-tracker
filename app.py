from flask import Flask,render_template,url_for,request,redirect,flash
import mysql.connector
from mysql.connector import IntegrityError
from werkzeug.security import generate_password_hash,check_password_hash


app=Flask(__name__)
app.secret_key="georges 2006"

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Georges 2006",
    database="cmt210"
)

mycursor=mydb.cursor()
sql="SELECT * FROM users"
mycursor.execute(sql)
myresult=mycursor.fetchall()

mycursor.close()

##Number of driver
    




@app.route("/")
def home():
    
    return render_template("Login.html")

###Login part am done

@app.route("/login" ,methods=["GET","POST"])
def login():
    
    
    mycursor_total_driver=mydb.cursor()
    sql_total_driver="SELECT COUNT(*) FROM users where role='driver'"
    mycursor_total_driver.execute(sql_total_driver)
    myresult_total_driver=mycursor_total_driver.fetchall()

    sql_total_route="SELECT COUNT(*) FROM routes"
    mycursor_total_driver.execute(sql_total_route)
    route_result=mycursor_total_driver.fetchall()

    sql_total_car ="SELECT COUNT(*) FROM cars"
    mycursor_total_driver.execute(sql_total_car)
    result_cars=mycursor_total_driver.fetchall()

    sql_total_makanga="SELECT COUNT(*) FROM users where role='makanga'"
    mycursor_total_driver.execute(sql_total_makanga)
    result_makanga=mycursor_total_driver.fetchall()

    
    message="please make sure your informations match"
    
    if request.method=="POST":
        id_=request.form.get("User_id")
        passwd=request.form.get("User_passwd")
    
#   passwd==x[6]  

        for x in myresult:
            z=[x[1]]
            print(x)
            
            if x[1]==id_ and check_password_hash(x[6],passwd) and x[5]=="admin":
                
                return render_template("main.html",total_driver=myresult_total_driver[0][0],user_id=x[1],user_name=x[2],user_contact=x[3],user_role=x[5],route_result=route_result[0][0],result_cars=result_cars[0][0],result_makanga=result_makanga[0][0])
                
            
            elif x[1]==id_ and check_password_hash(x[6],passwd) and x[5]=="driver":
                from datetime import datetime
                now=datetime.now()
                formatted=now.strftime("%Y-%m-%d %H:%M:%S")
                print(formatted)
                trip_cursor=mydb.cursor()
                trip_sql=f"SELECT * FROM assigments WHERE id_driver='{id_}' AND DATE(assig_date)=CURDATE() "
                
                trip_cursor.execute(trip_sql)
                trip_result=trip_cursor.fetchall()
                print(trip_result)
                   
                return render_template("driver_view.html",driver_id=x[1],role=x[5],name=x[2],phone=x[3],trip_result=trip_result)
            
            elif x[1]==id_ and check_password_hash(x[6],passwd) and x[5]=="makanga":
               from datetime import datetime
               nows=datetime.now()
               formatteds=nows.strftime("%Y-%m-%d %H:%M:%S")
               fast_cursor=mydb.cursor()
               fast_sql=f"SELECT * FROM assigments WHERE id_makanga='{id_}' AND DATE(assig_date)=CURDATE()"
               fast_cursor.execute(fast_sql)
               fast_result=fast_cursor.fetchall()
               return render_template("conductor_view.html",fast_result=fast_result,name=x[2],cond_id=x[1],role=x[5],phone=x[3])
        else :
            return render_template("Login.html",message=message)
    return render_template("Login.html")
                
            
   ##Add drivers 

@app.route("/add-drivers",methods=["GET","POST"])
def add_drivers():
    if request.method=="POST":
        driver_name_=request.form.get("driver_name")
        driver_id_=request.form.get("driver_id")
        driver_contact_=request.form.get("driver_contact")
        driver_age_=request.form.get("driver_age")
        driver_role_=request.form.get("driver_role")
        driver_passwd=request.form.get("driver_passwd")
        hash_passwd=generate_password_hash(driver_passwd)

        mycursor_driver=mydb.cursor()
        status="available"
        sql_driver="INSERT INTO users(id, name,contact,age,role,passwords,status) VALUES(%s,%s,%s,%s,%s,%s,%s)"
        val=(driver_id_ ,driver_name_, driver_contact_ ,driver_age_ ,driver_role_,hash_passwd,status)
        mycursor_driver.execute(sql_driver,val)
        mydb.commit()
        mycursor_driver.close()
        return redirect(url_for("add_drivers"))
        
    return render_template("add-drivers.html")
#delete drivers
@app.route("/delete-driver",methods=["GET","POST"])
def delete_driver():
    if request.method=="POST":
        driver_name=request.form.get("driver_name_delete")
        driver_id=request.form.get("driver_id_delete")
        mycursor_driver=mydb.cursor()

        sql=f"DELETE FROM users WHERE name=%s AND id=%s"
        mycursor_driver.execute(sql,(driver_name,driver_id))
        mydb.commit()
    return render_template("delete-driver.html")

#add makanga
@app.route("/add-makanga",methods=["GET","POST"])
def add_makanga():
    if request.method=="POST":
        makanga_name=request.form.get("makanga_name")
        makanga_id=request.form.get("makanga_id")
        makanga_contact=request.form.get("makanga_contact")
        makanga_age=request.form.get("makanga_age")
        makanga_role=request.form.get("makanga_role")
        makanga_passwd=request.form.get("makanga_passwd")
        hash_passwd=generate_password_hash(makanga_passwd)
        status="available"

        mycursor_makanga=mydb.cursor()
        makanga_sql="INSERT INTO users(id, name,contact,age,role,passwords,status) VALUES(%s,%s,%s,%s,%s,%s,%s)"
        val=(makanga_id,makanga_name,makanga_contact,makanga_age,makanga_role,hash_passwd,status)
        mycursor_makanga.execute(makanga_sql,val)
        mydb.commit()
        
        redirect(url_for("add_makanga"))
    return render_template("add-makanga.html")

##delete makanga
@app.route("/delete-makanga",methods=["GET","POST"])
def delete_makanga():
    if request.method=="POST":
            makanga_name=request.form.get("makanga_name_")
            makanga_id=request.form.get("makanga_id_")
            print(makanga_id,makanga_name)

            mycursor_makanga=mydb.cursor()
    
            delete_makanga_sql="DELETE FROM users WHERE name=%s AND id=%s"
            mycursor_makanga.execute(delete_makanga_sql,(makanga_name,makanga_id))
            mydb.commit()
                
    return render_template("delete-makanga.html")

## Add car
@app.route("/add-matatu",methods=["GET","POST"])
def add_matatu():
    if request.method=="POST":
        car_model=request.form.get("car_model")
        car_reg_number=request.form.get("car_reg_number")
        car_capacity=request.form.get("car_capacity")
        status="available"
        result_cursor=mydb.cursor()
        sql_res="SELECT * FROM cars"
        result_cursor.execute(sql_res)
        resilt=result_cursor.fetchall()
        
        try:       

            mycursor_car=mydb.cursor()
            car_sql="INSERT INTO cars(model,id,capacity,status) VALUES(%s,%s,%s,%s)"
            val=(car_model,car_reg_number,car_capacity,status)
            mycursor_car.execute(car_sql,val)
            mydb.commit()
            mycursor_car.close()
            return redirect(url_for("add_matatu"))
        except IntegrityError as err:
                               
            if err.errno ==1062:
                 result="Please This Car Id already exist "
            else:
                result=f"Database error:{err.msg}"
                
            return render_template("add-matatu.html",result=result)

        

    return render_template("add-matatu.html")

###Delete car
@app.route("/delete-matatu",methods=["GET","POST"])
def delete_matatu():
    if request.method=="POST":
        car_model=request.form.get("car_model")
        car_reg_num=request.form.get("car_reg_number")
        mycursor_delete_car=mydb.cursor()
        sql_delete_car="DELETE FROM cars WHERE model=%s AND id=%s"
        mycursor_delete_car.execute(sql_delete_car,(car_model,car_reg_num))
        mydb.commit()

    return render_template("delete-matatu.html")

##Add routes
@app.route("/add-route",methods=["GET","POST"])
def add_route():
    if request.method=="POST":
        route_destination=request.form.get("route_destination")
        route_id=request.form.get("route_id")
        route_fare=request.form.get("route_fare")
        mycursor_add_route=mydb.cursor()
        add_route_sql="INSERT INTO routes(destination,id,fare) VALUES(%s,%s,%s)"
        val=(route_destination,route_id,route_fare)
        mycursor_add_route.execute(add_route_sql,val)
        mydb.commit()
        mycursor_add_route.close()
        return redirect(url_for("add_route"))
    return render_template("add-routes.html")

###Delete route
@app.route("/delete-route",methods=["GET","POST"])
def delete_route():
    if request.method=="POST":
        # route_destination=request.form.get("route_name")
        route_id=request.form.get("route_id")
        mycursor_delete_route=mydb.cursor()
        del_sql="DELETE FROM routes  where id=%s"
        val=(route_id,)
        mycursor_delete_route.execute(del_sql,val)
        mydb.commit()

    return render_template("delete-route.html")


##Assign driver
@app.route("/assign-driver",methods=["GET","POST"])
def assign():
    ###select car
    message="available"
    mycursor_assign=mydb.cursor()
    assign_sql=f"SELECT model,id,capacity FROM cars WHERE status='{message}'"
    mycursor_assign.execute(assign_sql)
    assign_result=mycursor_assign.fetchall()
    # as_dr=assign_result[0],assign_result[1]
    
    ##select driver
    mycursor_assign_driver=mydb.cursor()
    fetch_driver=f"SELECT id,name,contact,age FROM users WHERE role='driver' AND  status='{message}' "
    mycursor_assign_driver.execute(fetch_driver)
    fetch_driver_result=mycursor_assign_driver.fetchall()


    ###seleect makanga
    mycursor_makanga=mydb.cursor()
    fetch_makanga=f"SELECT id,name,contact,age FROM users WHERE role='makanga' AND status='{message}'"
    mycursor_makanga.execute(fetch_makanga)
    fetch_makanga_result=mycursor_makanga.fetchall()
    


    

    if request.method=="POST":
        car=request.form.get("car_model")
        driver=request.form.get("driver_name")
        makanga=request.form.get("makanga_name")
        date=request.form.get("ass_date")
        comment=request.form.get("comment_value")
        
        
        
        mycursor_assign_add=mydb.cursor()
        assign_sql_add="INSERT INTO assigments(id_car,id_driver,id_makanga,assig_date,assign_comment) VALUES(%s,%s,%s,%s,%s)"
        val_=(car,driver,makanga,date,comment)
        mycursor_assign_add.execute(assign_sql_add, val_)
        mydb.commit()

        avail_driver_sql="UPDATE users SET status=%s WHERE id= %s"
        avail_driver=('active',driver)
        mycursor_assign_add.execute(avail_driver_sql,avail_driver)
        mydb.commit()

        avail_makanga_sql="UPDATE users SET status=%s WHERE id=%s"
        avail_mak=('active',makanga)
        mycursor_assign_add.execute(avail_makanga_sql,avail_mak)
        mydb.commit()

        avail_car_sql="UPDATE cars SET status=%s WHERE id=%s"
        avail_car=('active',car)
        mycursor_assign_add.execute(avail_car_sql,avail_car)
        mydb.commit()
              


    return render_template("assign-driver.html",result=assign_result,driver_fetched=fetch_driver_result,fetch_makanga_result=fetch_makanga_result)


@app.route("/revenu-record",methods=['GET','POST'])
def revenu():
    if request.method=='POST': 
        dates=request.form.get("revenu-date")
        amount=request.form.get("revenu-amount")
        categories=request.form.get("revenu-categ")
        descrption=request.form.get("revenu-desc")
        driver_id=request.form.get("revenu-driver-id")
        car_id=request.form.get("car_id_revenu")
        conductor_id=request.form.get("cond_id_revenu")
        status="revenu"

    
        revenu_cursor=mydb.cursor()
        revenu_sql="INSERT INTO transactions_revenu(dates,driver,amount,categories,descrption,statu) VALUES(%s,%s,%s,%s,%s,%s)"
        val=(dates,driver_id,amount,categories,descrption,status)
        revenu_cursor.execute(revenu_sql,val)
        mydb.commit()

        revenu_cursor=mydb.cursor()
        inact_sql=f"UPDATE users SET status='available' WHERE id='{driver_id}'"
        revenu_cursor.execute(inact_sql)
        mydb.commit()

        revenu_cursor=mydb.cursor()
        car_inact_sql=f"UPDATE cars SET status='available' WHERE id='{car_id}'"
        revenu_cursor.execute(car_inact_sql)
        mydb.commit()
        revenu_cursor=mydb.cursor()
        condu_inact_sql=f"UPDATE users SET status='available' WHERE id='{conductor_id}'" 
        revenu_cursor.execute(condu_inact_sql)
        mydb.commit()


    return render_template("revenu.html")

@app.route("/expense-record",methods=['GET','POST'])
def expense():
    if request.method=='POST':
        date=request.form.get("date")
        amount=request.form.get("amount")
        categories=request.form.get("categories")
        description=request.form.get("description")
        status="expense"

        expense_cursor=mydb.cursor()
        expense_sql="INSERT INTO transaction_expense(date,amount,categories,description,statu) VALUES(%s,%s,%s,%s,%s)"
        val=(date,amount,categories,description,status)
        expense_cursor.execute(expense_sql,val)
        mydb.commit()
    return render_template("expense.html")

@app.route("/spreed-sheet",methods=['GET','POST'])
def sheet():
    revenu_cursor=mydb.cursor()
    revenu_sql="SELECT * FROM transactions_revenu"
    revenu_cursor.execute(revenu_sql)
    revenu_result=revenu_cursor.fetchall()
    expense_cursor=mydb.cursor()
    expense_sql="SELECT amount FROM transaction_expense"
    expense_cursor.execute(expense_sql)
    expense_result=expense_cursor.fetchall()
    
    expense_sum=0
    for n in expense_result:
        items=n[0]
        expense_sum+=items
        

    total_sum=0
    for y in revenu_result:
        item=y[3]
        total_sum+=item
    net_benefit=total_sum-expense_sum
    if net_benefit<2000:
        import smtplib
        admin_email="djodjokambamba031@gmail.com"
        my_email="cartracking500@gmail.com"
        app_passwd="ublm vadh whvr foyc"
        connection=smtplib.SMTP("smtp.gmail.com")
        connection.starttls()
        connection.login(user=my_email,password=app_passwd)
        connection.sendmail(from_addr=my_email,to_addrs=admin_email,msg=f"Good morning dear Admin your business expense have increased significntly and is {net_benefit} ksh ,identfy the possible causes and take necessary actions")
    return render_template("spreed-sheet.html" ,rev_res=revenu_result,revenu=total_sum,expense_sum=expense_sum,net_benefit=net_benefit)



##### Alert User admin when thry exceed their budget and predict a risk of failing








if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,debug=False)

    
