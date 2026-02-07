def temperature_status(temp):
    if temp < 10:
        return "Cold"
    elif 10 <= temp <= 25:
        return "Warm"
    else:
        return "Hot"