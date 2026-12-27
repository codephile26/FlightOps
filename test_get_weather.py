# Test file for get_weather tool. Helps to test service failure scenario

from tools import get_weather

print(get_weather("DEL"))
print(get_weather("XYZ"))
print(get_weather("BLR"))