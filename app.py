from flask import Flask,render_template,url_for,request,redirect,flash
import mysql.connector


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
    
    

        for x in myresult:
            z=[x[1]]
            print(x)
            if x[1]==id_ and passwd==x[6] and x[5]=="admin":
                return render_template("main.html",total_driver=myresult_total_driver[0][0],user_id=x[1],user_name=x[2],user_contact=x[3],user_role=x[5],route_result=route_result[0][0],result_cars=result_cars[0][0],result_makanga=result_makanga[0][0])
                
            
            elif x[1]==id_ and passwd==x[6] and x[5]=="driver":
               return render_template("delete-driver.html")
            elif x[1]==id_ and passwd==x[6] and x[5]=="makanga":
               return render_template("delete-makanga.html")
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


        mycursor_driver=mydb.cursor()

        sql_driver="INSERT INTO users(id, name,contact,age,role,passwords) VALUES(%s,%s,%s,%s,%s,%s)"
        val=(driver_id_ ,driver_name_, driver_contact_ ,driver_age_ ,driver_role_,driver_passwd)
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
        

        mycursor_makanga=mydb.cursor()
        makanga_sql="INSERT INTO users(id, name,contact,age,role,passwords) VALUES(%s,%s,%s,%s,%s,%s)"
        val=(makanga_id,makanga_name,makanga_contact,makanga_age,makanga_role,makanga_passwd)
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

        mycursor_car=mydb.cursor()
        car_sql="INSERT INTO cars(model,id,capacity) VALUES(%s,%s,%s)"
        val=(car_model,car_reg_number,car_capacity)
        mycursor_car.execute(car_sql,val)
        mydb.commit()
        mycursor_car.close()
        return redirect(url_for("add_matatu"))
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
    mycursor_assign=mydb.cursor()
    assign_sql="SELECT model,id,capacity FROM cars"
    mycursor_assign.execute(assign_sql)
    assign_result=mycursor_assign.fetchall()
    as_dr=assign_result[0],assign_result[1]
    
    ##select driver
    mycursor_assign_driver=mydb.cursor()
    fetch_driver="SELECT id,name,contact,age FROM users WHERE role='driver' "
    mycursor_assign_driver.execute(fetch_driver)
    fetch_driver_result=mycursor_assign_driver.fetchall()


    ###seleect makanga
    mycursor_makanga=mydb.cursor()
    fetch_makanga="SELECT id,name,contact,age FROM users WHERE role='makanga'"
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


    return render_template("assign-driver.html",result=as_dr,driver_fetched=fetch_driver_result,fetch_makanga_result=fetch_makanga_result)







    








if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,debug=False)

    
