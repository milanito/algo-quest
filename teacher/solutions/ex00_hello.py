def shelf_size(shelf):
    return len(shelf)


def welcome(name):
    return "Welcome to the Library, " + name + "!"


def welcome_all(names):
    result = []
    for i in range(len(names)):
        result.append(welcome(names[i]))
    return result
