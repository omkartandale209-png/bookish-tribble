class course_info:
    collegename = "saraswati"
    def _init_(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def showinfo(self):
        print(f"my course is{self.course_name}")
        print(f"of duration {self.duration} at {course_info.collegename}")

c1 = course_info("computer engineering", 4)

c1.showinfo()
































