import pandas as pd #For CSV handling
import numpy as np # for array and numerical operations
import matplotlib.pyplot as plt # for visualization

#Enhance the existing Weather App to allow users to add new weather
#stations, including stations from different cities, and input or update
#multiple rows of weather data (at least 10 rows per session). Users should be
#able to manually enter dates and other weather parameters, with the
#program validating all inputs. The app will update the CSV file with this new
#information, perform data analysis, and display visualizations reflecting the
#changes. Optionally, the app may also fetch live weather data for newly
#added stations.

df = pd.read_csv('WeatherStationData - WeatherStationData.csv')

print("Welcome to the Weather Station Data Analysis Program!")

print("Please select an option:")
print("1. View all weather station data")
print("2. Create new weather station")
print("3. View weather station by location")
print("4. Compare weather data by location")
print("5. Change data by location")
print("6. Delete weather station by location")
print("7. Exit")

def get_user_choice():
    while True:
        try:
            choice = int(input("Enter your choice (1, 2, 3, 4, 5, 6, or 7): "))   
            if choice in [1, 2, 3, 4, 5, 6, 7]:
                return choice
            else:
                print("Invalid choice. Please enter 1, 2, 3, 4, 5, 6, or 7.")
        except ValueError:
            print("Invalid input. Please enter a number (1, 2, 3, 4, 5, 6, or 7).")

choice = get_user_choice()


if choice == 2:
    print("------> Create new weather station")
    new_location = input("Enter the location of the new weather station: ")
    new_date = input("Enter the date (YYYY-MM-DD): ")
    new_temp_high = float(input("Enter the highest temperature (F): "))
    new_temp_low = float(input("Enter the lowest temperature (F): "))
    new_humidity = float(input("Enter the humidity (%): "))
    new_wind = float(input("Enter the wind speed (mph): "))

    new_data = pd.DataFrame({
        "Location": [new_location],
        "Date": [new_date],
        "Temperature Highest": [new_temp_high],
        "Temperature Lowest": [new_temp_low],
        "Humidity (%)": [new_humidity],
        "Wind in mph": [new_wind]
    })

    df = pd.concat([df, new_data], ignore_index=True)
    print("New weather station data added successfully!")

if choice == 1:
    print("------> File information : ALL")
    print(df.info())

    print("------> File information : First five rows")
    print(df.head(5))

    location = input("Enter the location of the weather station: ")
    filtered_df = df[df["Location"] == location]
    print(f"------> File information : {location}")
    print(filtered_df.info())



if choice == 3:
           
    print("------> View weather station by location")
    location = input("Enter the location of the weather station: ")
    filtered_df = df[df["Location"] == location]
    if not filtered_df.empty:
        print(f"------> File information : {location}")
        print(filtered_df.info())
        print(filtered_df.head(5))
    else:
        print(f"No data found for location: {location}")

if choice == 4:
    location1 = input("choose location 1: ")
    location2 = input("choose location 2: ")
    df_location1 = df["Location"] == location1
    df_location2 = df["Location"] == location2
    if df_location1.any() and df_location2.any():
        print(f"------> File information : {location1}")
        print(df[df_location1].info())
        print(df[df_location1].head(5))

        print(f"------> File information : {location2}")
        print(df[df_location2].info())
        print(df[df_location2].head(5))
    else:
        print("One or both locations not found in the data.")


if choice == 5:
    print("------> change data by location")
    location = input("Enter the location of the weather station to update: ")
    if location in df["Location"].values:
        new_date = input("Enter the new date (YYYY-MM-DD): ")
        new_temp_high = float(input("Enter the new highest temperature (F): "))
        new_temp_low = float(input("Enter the new lowest temperature (F): "))
        new_humidity = float(input("Enter the new humidity (%): "))
        new_wind = float(input("Enter the new wind speed (mph): "))

        df.loc[df["Location"] == location, ["Date", "Temperature Highest", "Temperature Lowest", "Humidity (%)", "Wind in mph"]] = [new_date, new_temp_high, new_temp_low, new_humidity, new_wind]
        print(f"Weather station data for location '{location}' has been updated.")
    else:
        print(f"No data found for location: {location}")


        
if choice == 6:
    print("------> Delete weather station by location")
    location = input("Enter the location of the weather station to delete: ")
    df = df[df["Location"] != location]
    print(f"Weather station data for location '{location}' has been deleted.")

if choice == 7:
    print("Exiting the program. Goodbye!")

df.to_csv('WeatherStationData - WeatherStationData.csv', index=False)