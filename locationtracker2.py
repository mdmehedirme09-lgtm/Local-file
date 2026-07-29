import phonenumbers
from phonenumbers import geocoder

number = "+8801718802224"

ch_number = phonenumbers.parse(number, "IN")

print(geocoder.description_for_number(ch_number, "en"))