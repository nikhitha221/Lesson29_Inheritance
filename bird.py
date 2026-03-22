class Bird:
    def __init__ (self):
        print("Bird is ready")

    def whoisthis(self):
        print("Bird")

    def swim(self):
        print("Swim faster")

class Pigeon(Bird):
    def __init__ (self):
        super().__init__()
        print("Pigeon is ready")

    def whoisthis(self):
        print("Pigeon")

    def run(self):
        print("Run faster")

pigeons = Pigeon()
pigeons.whoisthis()
pigeons.swim()
pigeons.run()