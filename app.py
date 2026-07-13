
from flask import Flask, render_template, request
import requests, os
from datetime import datetime

app = Flask(__name__)
API_KEY ="4277fd4d5b4eb0529422514f91631ecc"

@app.route("/", methods=["GET","POST"])
def index():
    weather=None
    if request.method=="POST":
        city=request.form.get("city","").strip()
        if city:
            url="https://api.openweathermap.org/data/2.5/weather"
            params={"q":city,"appid":API_KEY,"units":"metric"}
            try:
                r=requests.get(url,params=params,timeout=10)
                data=r.json()
                if r.status_code==200:
                    weather={
                        "city":data["name"],
                        "country":data["sys"]["country"],
                        "temp":round(data["main"]["temp"]),
                        "feels":round(data["main"]["feels_like"]),
                        "humidity":data["main"]["humidity"],
                        "pressure":data["main"]["pressure"],
                        "wind":data["wind"]["speed"],
                        "visibility":data.get("visibility",0)//1000,
                        "desc":data["weather"][0]["description"].title(),
                        "icon":data["weather"][0]["icon"],
                        "sunrise":datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p"),
                        "sunset":datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")
                    }
                else:
                    weather={"error":data.get("message","City not found")}
            except Exception:
                weather={"error":"Unable to fetch weather data."}
    return render_template("index.html",weather=weather)

if __name__=="__main__":
    app.run(debug=True)
