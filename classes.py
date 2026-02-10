class Dog():
    tail = 1
    ears = 2
    paws = 4
    nose = 1
    legs = 4
    mouth = 1

    def bark(self):
        print("woof - woof")

    def sniff(self):
        print("sniff - sniff")

    def sleep(self):
        print("the dog sleeps calmly")

pug = Dog()
golden_retreiver = Dog()
bulldog = Dog()

print(pug.tail)
print(golden_retreiver.legs,golden_retreiver.nose)
bulldog.sleep()
golden_retreiver.sniff()
