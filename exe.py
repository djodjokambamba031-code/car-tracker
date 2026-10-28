



def train(train_number,depart_time,fare,destination,arrival_time,depart_day):
    return train_number,depart_time,fare,destination,arrival_time,depart_day


list_all_train=[
    train(1,200,340,"kigali",400,"tuesday"),
    train(2,120,245,"nairobi",600,"monday"),
    train(3,250,330,"mombasa",30,"sunday")
]



def avail_train(depert_time_,destination_,depart_day_):
        found_train=False

        
        for trains in list_all_train:
            if trains[1]==depert_time_ and trains[3]==destination_ and trains[5]==depart_day_:
                print (f"you got a train with numbers:{trains[0]},fare:{trains[2]} and arrival time:{trains[4]}")
                found_train=True
        if  not found_train:
            print("no trains found")
                
depert_time_=int(input("key in depart time::"))
destination_=input("destination::")
depart_day_=input("depart day::")


avail_train(depert_time_, destination_, depart_day_)
            

