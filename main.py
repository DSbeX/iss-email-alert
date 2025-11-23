import requests
from datetime import datetime, timezone
import smtplib
import time

MY_EMAIL = "dsbex123@gmail.com"
MY_PASSWORD = "lovecodingwithpython"
MY_LAT = 43.849579
MY_LONG = 25.955231


def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    if MY_LAT - 5 <= iss_latitude <= MY_LAT + 5 and MY_LONG - 5 <= iss_longitude <= MY_LONG + 5:
        return True


def is_night():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()

    sunrise_hour = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset_hour = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now_hour = datetime.now(timezone.utc).hour

    if time_now_hour >= sunset_hour or time_now_hour <= sunrise_hour:
        return True


def send_email():
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg="Subject:Look Up \n\nThe ISS is above you in the sky."
        )


def main():
    already_sent = False
    while True:
        time.sleep(60)
        try:
            if is_iss_overhead() and is_night():
                if not already_sent:
                    send_email()
                    already_sent = True
                else:
                    already_sent = False
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
