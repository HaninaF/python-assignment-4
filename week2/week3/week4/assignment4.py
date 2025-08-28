file=open("assignment.txt","w")
file.write("Today is sooo cold")
#reading the file
file=open("assignment.txt","r")
data=file.read()
print(data)
#modify content
modified_content=data.upper()
#writing the modified content back to the file
file=open("modified.txt","w")
file.write(modified_content)
print("Content modified and saved to modified.txt")

filename=input("Enter the filename for reading: ")
#error handling using try and except
try:
    file=open(filename, "r")
    content=file.read()
    print(content)
except FileNotFoundError:
    print("File not found")
finally:
    file.close()