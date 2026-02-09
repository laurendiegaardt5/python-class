#A module in Python is simply a file that contains Python 










import datetime
import math

#pip modules
import camelcase
import numpy
import pandas
import requests
import pytest 
import flask

today = datetime.date.today()

month = datetime.date.today().month

day = datetime.date.today().day

time = datetime.datetime.now().time()
print(today)
print(month)
print(day)
print(time)

#math
print(math.sqrt(25))
print(math.sqrt(9))
print(math.sqrt(64))
print(math.sqrt(105))

print(math.pi)

c = camelcase.CamelCase()
text = "hello world"
print(c.hump(text))