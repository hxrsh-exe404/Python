'r'  # Read mode – Opens a file for reading.
'w'  # Write mode – Opens a file for writing; overwrites existing content.
'x'  # Create mode – Creates a new file; raises an error if the file already exists.
'a'  # Append mode – Adds new data at the end of the file.
'b'  # Binary mode – Opens a file in binary format.
't'  # Text mode – Opens a file in text format (default mode).
'+'  # Update mode – Opens a file for both reading and writing.
'r+'  # Read and write.
'w+'  # Write and read; overwrites existing content.
'a+'  # Append and read.
'rb'  # Read a file in binary mode.
'wb'  # Write a file in binary mode.

f = open("Python/demo.txt", "r")   # r --> defult open for reading 
data = f.read(5)   # read entire file
line1 = f.readline()  # reads one line at a time

print("5 letters : ",data)
print("line 1 : ",line1)
print(type(data))

f.close()