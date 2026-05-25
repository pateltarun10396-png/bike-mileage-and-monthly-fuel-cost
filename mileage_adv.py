print(f'''
====================================================
            SMART BIKE ANALYTICS SYSTEM
====================================================


 ''')
name=input('bike name\t:')
trip_date=input("trip date\t:")
driver_name=input("Driver Name\t :")

print(''' 
----------------------------------------------------
                 TRIP INFORMATION
----------------------------------------------------
''')
Starting_Odometer=int(input(" Starting Odometer \t:"))
Ending_Odometer=int(input(" Ending Odometer  \t:"))
Total_Distance=Ending_Odometer-Starting_Odometer
print(f"Total Distance\t:{Total_Distance} km")

Fuel_Filled=float(input(" Fuel Filled  \t:"))
Petrol_Price=int(input(" Petrol Price  \t:"))

print(''' 
----------------------------------------------------
                 PERFORMANCE REPORT
----------------------------------------------------
''')
Bike_Mileage=Total_Distance/Fuel_Filled        
Fuel_Cost=Fuel_Filled*Petrol_Price
Cost_Per=Fuel_Cost/Total_Distance

print(f"Bike Mileage \t :{Bike_Mileage} km/l")
print(f"Fuel Cost \t:{Fuel_Cost}")
print(f"Cost Per KM \t:{Cost_Per} ")

if(Bike_Mileage>=40):
    print('Average Fuel Efficiency: EXCELLENT')
else:
    print("poor avg")

print(""" ----------------------------------------------------
               ESTIMATED MONTHLY REPORT
----------------------------------------------------""")

daily=int(input("Daily Travel \t: "))
monthly=daily*30
print(f'Estimated Monthly KM \t:{monthly} km')

m_fuel_need=monthly/Bike_Mileage
print(f'Monthly Fuel Needed \t:{m_fuel_need} litres')

m_fuelcost=monthly*Cost_Per
print(f'Monthly Petrol Cost  \t:{m_fuelcost}')





print(""" 
THANK YOU FOR USING
SMART BIKE ANALYTICS SYSTEM
====================================================
""")   