class Programming_languages:
    def __init__(self, name, year):
        self.name = name
        self.year = year
        self.creator_name = None
        self.purpose_desc = None
        self.image_desc = None
        self.users_count = None

    def creator(self, creator_name):
        self.creator_name = creator_name
        return f"{self.name} creator set to {creator_name}"

    def info(self):
        info = f"{self.name} is programming language name"
        if self.creator_name:
            info += f" was created by {self.creator_name} in {self.year}"
        return info

    def purpose(self, purpose):
        self.purpose_desc = purpose
        return f"{self.name} is for {self.purpose_desc}"

    def image(self, image):
        self.image_desc = image
        return f"{self.name}'s image is {self.image_desc}"

    def users(self, users):
        self.users_count = users
        return f"{self.name} has {self.users_count} users worldwide"


class Python(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)


class CSharp(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)


class CLanguage(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)


class JavaScript(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class HTML(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class Flutter(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)

class SQL(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class Swift(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class Kotlin(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class Rust(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class Ruby(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class Go(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)
class PHP(Programming_languages):
    def __init__(self, name, year):
        super().__init__(name, year)


