import requests
import tkinter as tk
API_KEY = "29c1d3bffac93ba310c365dd215b3f6e"

window = tk.Tk()
window.title('weather app')
window.geometry('300x400')

city_entry = tk.Entry(window)
city_entry.pack(pady=10)

search_button = tk.Button(window, text='search')
search_button.pack(pady=10)

result_label = tk.Label(window, text='enter city...')
result_label.pack(pady=20)

def get_weather():
            city_name = city_entry.get()
            url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric'
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                temp = data['main']['temp']
                humidity = data['main']['humidity']
                description = data['weather'][0]['description']
                city = data['name']
                result_label.config(text=f'temp: {temp}c\ncondition: {description}\nhumidity: {humidity}%', fg='green')
            elif response.status_code == 404:
                result_label.config(text='city not found', fg='red')
            elif response.status_code == 401:
                result_label.config(text='api key error', fg='red')

search_button.config(command=get_weather)
window.mainloop()