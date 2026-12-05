class india():
    def capital(self):
        print("NEW DELHI is the capital of india")

    def language(self):
        print("HINDI is widely spoken language of india")

    def type(self):
        print("INDIA is a DEVLOPING country")

class usa():
    def capital(self):
        print("WASHINGTON D.C is the capital of usa")

    def language(self):
        print("ENGLISH is primarly spoken in usa")

    def type(self):
        print("USA is a DEVELOPED country")

obj_ind=india()
obj_usa=usa()

for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()