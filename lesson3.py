city = input("Write the name of the city")
temp = float(input("write the temp in celsius"))
if temp>35:
    print("its hot outside stay indoors and put on ur fans")

if temp > 25:
    print("Great day to go outside")
else:
    print("Grab a jacket before u go out!")
if temp > 35:
    print("Scorching Hot")
elif temp>25:
    print("Warm and Sunny")
elif temp>15:
    print("Cool and Breezy")
else:
    print("Cold for everything else")

import datetime
import calendar

dd = datetime.datetime.now()
print(city,dd)
cc = calendar.calendar(dd.year)
print(cc)
