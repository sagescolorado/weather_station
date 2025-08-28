#!/usr/bin/python3
from time import sleep
from Adafruit_IO import Client, Dashboard, Feed, RequestError
import os, glob, time

# add the lines below to /etc/modules (reboot to take effect)
# w1-gpio
# w1-therm


# Set to your Adafruit IO key.
# Remember, your key is a secret,
# so make sure not to publish it when you publish this code!
ADAFRUIT_IO_KEY = 'IO_Key'

# Set to your Adafruit IO username.
# (go to https://accounts.adafruit.com to find your username)
ADAFRUIT_IO_USERNAME = 'IO_Name'



# Create an instance of the REST client.
aio = Client(ADAFRUIT_IO_USERNAME, ADAFRUIT_IO_KEY)

# Create new feeds
try:
    aio.create_feed(Feed(name="OTemperature"))
    aio.create_feed(Feed(name="GTemperature"))
    print("Feeds created!")
except RequestError:
    print("Feeds already exist!")

otemperature_feed = aio.feeds('otemperature')
gtemperature_feed = aio.feeds('gtemperature')

# Create new dashboard
try:
    dashboard = aio.create_dashboard(Dashboard(name="Weather Dashboard"))
    print("Dashboard created!")
except RequestError:
    print("Dashboard already exists!")

dashboard = aio.dashboards('weather-dashboard')

print("Find your dashboard at: " +
      "https://io.adafruit.com/{0}/dashboards/{1}".format(ADAFRUIT_IO_USERNAME,
                                                          dashboard.key))


class DS18B20(object):
    def __init__(self):
        self.device_file = glob.glob("/sys/bus/w1/devices/28*")[0] + "/w1_slave"
        self.device_file1 = glob.glob("/sys/bus/w1/devices/28*")[1] + "/w1_slave"

    def read_temp_raw(self):
        f = open(self.device_file, "r")
        lines = f.readlines()
        f.close()
        return lines
    
    def read_temp_raw(self):
        f = open(self.device_file1, "r")
        lines = f.readlines()
        f.close()
        return lines

    def crc_check(self, lines):
        return lines[0].strip()[-3:] == "YES"

    def read_temp(self):
        temp_c = -255
        attempts = 0

        lines = self.read_temp_raw()
        success = self.crc_check(lines)

        while not success and attempts < 3:
            time.sleep(.2)
            lines = self.read_temp_raw()
            success = self.crc_check(lines)
            attempts += 1

        if success:
            temp_line = lines[1]
            equal_pos = temp_line.find("t=")
            if equal_pos != -1:
                temp_string = temp_line[equal_pos+2:]
                temp_c = float(temp_string) / 1000.0
                temp_f = temp_c * 9.0 / 5.0 + 32.0

        return temp_f

while True:
    
    temperature = "Temp: %s F" % DS18B20().read_temp()
    #convert to Farenhite
    #temperature_in_f = sensor.temperature*1.8+32


    try:
        #aio.send_data(temperature_feed.key, temperature) <--This is C, we want F)
        aio.send_data(otemperature_feed.key, temperature )
        aio.send_data(gtemperature_feed.key, temperature )

        print('Data sent to adafruit.io')
    except Exception as e:
        print(e)

    # leave at least 30 seconds between updates for free Adafruit.io accounts
    sleep(30.0)


if __name__ == "__main__":
    obj = DS18B20()
    print("Temp: %s F" % obj.read_temp())
