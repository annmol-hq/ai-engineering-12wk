class Learner:
    # __init__ runs when you create an object; self is the object itself
    def __init__(self, name, weeks_done=0):
        self.name = name
        self.weeks_done = weeks_done

    # A method is a function that belongs to the class
    def progress(self, total=12):
        return f"{self.name}: {self.weeks_done}/{total} weeks"

# This block runs only when you execute the file directly, not when it's imported
if __name__ == "__main__":
    print(Learner("Annmol", 1).progress())
