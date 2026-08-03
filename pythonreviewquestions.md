Python Basics
List: What is a list, and when would you use one in Python?
A list is an ordered, mutable collection that can store multiple items, including duplicate values. You use a list when you need to store and modify a group of related items.
Tuple: How is a tuple different from a list?
A tuple is immutable (cannot be changed after it is created), while a list is mutable (can be changed).
Set: What makes a set different from a list?
A set is an unordered collection of unique elements, while a list is an ordered collection that allows duplicate elements.
Mutable: What does it mean if an object is mutable?
A mutable object can be changed or edited after it is created.
Immutable: What does it mean if an object is immutable?
An immutable object cannot be changed after it is created.
Functions & Dictionary Methods
len(): What does the len() function return?
The len() function returns the number of items or elements in an object, such as a list, tuple, string, or dictionary.
.get(): Why would you use the .get() method with a dictionary?
You use .get() to safely retrieve a value by its key. If the key does not exist, it returns None (or a default value you specify) instead of causing an error.
.length(): Is .length() a valid Python method? If not, what should you use instead?
No. Python does not have a .length() method. Use the len() function instead.
.keys(): What information does the .keys() method return?
The .keys() method returns all the keys in a dictionary.
.values(): What information does the .values() method return?
The .values() method returns all the values in a dictionary.
List Methods
.remove(): What does the .remove() method do to a list?
It removes the first occurrence of a specified value from the list.
.pop(): How is .pop() different from .remove()?
.pop() removes an item by its index (or the last item if no index is given) and returns it. .remove() removes an item by its value and does not return it.
.sort(): What happens when you use .sort() on a list?
It sorts the list in place, either alphabetically or numerically by default.
.append(): What does the .append() method do?
It adds one item to the end of a list.
.insert(): How is .insert() different from .append()?
.insert() adds an item at a specific position in the list, while .append() always adds an item to the end.
Object-Oriented Programming (OOP)
Class: What is a class in Python?
A class is a blueprint or template for creating objects. It defines the attributes and methods that its objects will have.
Object: What is an object, and how is it related to a class?
An object is an instance of a class. A class is the blueprint, and an object is the actual thing created from that blueprint.
Abstraction: What is abstraction, and why is it useful?
Abstraction hides unnecessary details and exposes only the essential features, making programs easier to understand and use.
Encapsulation: How does encapsulation help protect an object's data?
Encapsulation keeps data and methods together in a class and controls access to the data, helping protect it from unintended changes.
Inheritance: What is inheritance, and why is it useful?
Inheritance allows one class to inherit attributes and methods from another class, promoting code reuse and reducing duplication.
Polymorphism: How can different classes use the same method name but produce different results?
Different classes can define the same method in their own way, so calling the same method name on different objects produces behavior specific to each class.
Constructor: What is a constructor (__init__()), and when is it automatically called?
A constructor is the __init__() method. It is automatically called when a new object is created and is used to initialize the object's attributes.
Challenge Questions
Which Python collection type cannot be changed after it is created?
A tuple.
Which collection automatically removes duplicate values?
A set.
What is the difference between a list and a dictionary?
A list stores ordered items that are accessed by index, while a dictionary stores key-value pairs that are accessed by key.
Which list method would you use to add an item to the end of a list?
.append()
Which dictionary method would you use to safely retrieve a value by its key?
.get()
What is the difference between a class and an object?
A class is a blueprint for creating objects, while an object is an instance of a class.
How do inheritance and polymorphism work together in object-oriented programming?
Inheritance allows classes to share code from a parent class, while polymorphism allows child classes to provide their own versions of inherited methods.
Why are constructors important when creating objects?
Constructors initialize an object's attributes and ensure the object starts with the data it needs.

chatgpt link: https://chatgpt.com/s/t_6a70dda0e1a081918f1121bba652cc67