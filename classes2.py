class Home():
    windows = 2
    roof = 1
    door = 1
    rooms = 3
    toilets = 2

    def knocking(self):
        print("someone is at the door")

    def cooking(self):
        print("someone is cooking")

    def snoring(self):
        print("someone is snoring")

mansion = Home()
appartment = Home()
villa = Home()

print(mansion.toilets)
villa.cooking()
appartment.snoring()
mansion.knocking()