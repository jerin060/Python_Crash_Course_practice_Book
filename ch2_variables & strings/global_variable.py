message = "Python is awesome!"

def myfunction():
    print(message)
    print("I am learning python and " + message)
myfunction()

def my_func():
    message = "Python is fun!"
    print("I love python. " + message)

my_func()
print("Python is fun. " + message)

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)


name = "awesome"
def myfunc1():
  global name
  name = "fantastic"

myfunc1()

print("Python is " + name)
