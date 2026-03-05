


text = "Python Programming"

print(text[0])   # Output: 'P' which is 1st character
print(text[-1])  # Output: 'g' which is last character
print(text[0:6]) # Output: 'Python' from abjad 0 to 5
print(text[7:])  # Output: 'Programming' from abjad 7 to end
print(text[:6])  # Output:  from start to abjad 5

name = "bob the builder"

print(len(name))          # Output: 15
print(name.strip())   # Output: 'bob the builder' (removes leading/trailing whitespace)
print(name.upper())   # Output: 'BOB THE BUILDER' (converts to uppercase)
print(name.lower())   # Output: 'bob the builder' (converts to lowercase)
print(name.title())   # Output: 'Bob The Builder' (capitalizes first letter of each word)
print(name.replace("bob", "jane"))  # Output: 'jane the builder'


name = "John Doe"
age = 30

message_1 = f"My name is {name} and I am {age} years old."
message_2 = "My name is {} and I am {} years old".format (name,age)
message_3 = "My name is %s and I am %d years old." % (name, age)

print (message_1)
print (message_2)
print (message_3)


# MAKESURE tekan ctrl S supaya FILE IS SAVE AND UPDATED

text = """Python is a powerful programming language. It's easy to learn and versatile!
You can use Python for web development, data science, and automation. The syntax is clean and readable.
This makes Python perfect for beginners and experts alike."""

char_count = len(text)
char_count_no_spaces = len(text.replace(" ",""))
word_count = len(text.split())
sentence_count = text.count(',') + text.count ('|') + text.count('?')

print(f"character count (including spaces): {char_count}")
print(f"character count (excluding spaces): {char_count_no_spaces}")
print(f"word count : {word_count}")

# MAKESURE tekan ctrl S supaya file is updated