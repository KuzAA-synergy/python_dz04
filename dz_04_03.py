inp_sec = int(input("Введите количество секунд: "))
hours = inp_sec // 3600
minutes = (inp_sec % 3600) // 60
seconds = inp_sec % 60

formatted_time = str(hours) + ":" + str(minutes) + ":" + str(seconds)
print(formatted_time)