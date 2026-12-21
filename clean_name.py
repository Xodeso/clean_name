def main():
    name = input("Hallo, wie heißt du denn? ")
    name= cleaned_name(name)
    age = int(input("Und wie alt bist du? "))
    age10 = age + 10
    print (f"Krass {name}, in 10 Jahren bist du dann einfach schon {age10} Jahre alt.")
def cleaned_name(name):
    name = name.strip().title()
    return name
main()