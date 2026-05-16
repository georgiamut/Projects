color = input("Enter the traffic light color:")
color = color.lower()
if color == "red":
    print("STOP! Do not cross")
elif color == "orange/yellow":
        print("CAUTION! Prepare to stop")
elif color == "green":
        print("GO! Y ou may cross safely")
else:
    print("Invalid color! Traffic lights are only RED,ORANGE/YELLOW,GREEN")
