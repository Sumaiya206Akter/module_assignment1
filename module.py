

def daily_schedule_now():
    from datetime import datetime, time
    import pytz
    timeyet = datetime.now(pytz.timezone("Asia/Dhaka"))
    # hour = int(timeyet.strftime("%I"))
    # minute = int(timeyet.strftime("%M"))

    times = timeyet.time()
    ampm = timeyet.strftime("%p")
    day = timeyet.strftime("%a")
    print(timeyet.strftime("%c"))
    print(times.strftime("%I:%M"))
    
    if times == time(5,0) and ampm == "AM" :
        print("Weak up! this is your weakup time. ")
    elif times >= time(5, 0) and times < time(6, 0) and ampm == "AM":
        print("5:00 to 6:00 your work is get fresh,perform salah, and quran recitation. your next work is study from 6:00") 
    elif times >= time(6,0 ) and times < time(9,0) and ampm == "AM" and day not in ['Fri'] : 
        print("this is your study time. your next work is breakfast from 9:00")
    elif times >= time(9, 0) and times <= time(9,30) and ampm == "AM" :
        print("this is your breakfast time . your next work is study from 9:30 ")
    elif times >= time(9,30) and times < time(12, 30) and ampm == "AM":
        print("this is your stydy time. your breaktime is from 12:30")
    elif times >= time(12, 30) and times < time(14, 0):
        print("this is your lunch break. your next work is practice python from 2:00")
    elif times >= time(14, 0) and times < time(15, 30):
        print("this is your python practice time and your next work are going tuition ")
    elif times >= time(15, 30) and times < time(18, 40) and day not in ['Fri']:
        print("this is your tuition time")
    elif times >= time(18, 40) and times < time(19, 10):
        print("this is a quick break for magrib salah and evening snakes")
    elif times >= time(19, 10) and times < time(22, 10):
        print("this is your web class and practice time")
    elif times >= time(22, 10) and times < time(23, 0):
        print("this is time for have lunch and perform ishar salah ")
    elif times >= time(23,0) and times < time(5, 0):
        print("this is your sleeping time. now go to sleep why you running code in this time?")
    else :
        print("this is your weekend")
        

def my_daily_routine():
    print("\n ------------------- MY DAILY ROUTINE -----------------\n")
    print(f" weakup at 5:00 am \n 5:00 am to 6:00 am - fresh , namaj, quran recitation,  etc \n 6:00 am to  9:00 am - study \n 9:00 am to 9:30 am - breakfast and break \n 9:30 am to 12:30 pm -study \n 12:30 pm to 14:00 pm - shawer , namaj, lunch + rest \n 14:00 pm to 15:30 pm - python practice \n 15:30 pm to 15:40 pm - ready for go tuition \n 15:40 pm to 18:40 pm - tuition  \n 18:40 pm to 19:10 pm - namaj, break, snake \n 19:10 pm to 22:10 pm - web class and practice \n 22:10 pm to 23:00 pm - namaj , dinner \n 23:00 pm to 5:00 am - Sleeping time")
