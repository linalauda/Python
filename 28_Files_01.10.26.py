# Open a file - open("filename", "w")
#"x" - create a new file - will create a new file 
#"a" - append - will create a new file if one does not exist 
#"w" - write - will create a new file if one does not exist 
#"r" - read - opens file for read 
my_file = open("myfile.txt", "w")
my_file.write("i am writing to a file in pythin")
#my_file.close()
#print(my_file)

#open for reading
my_file = open("myfile.txt", "r")

#reading from a File 
my_file = open("myfile.txt", "r")
print(my_file.read())  # Read the entire file

my_file.close()

my_file2 = open("myfile2.txt", "w")  # Create a new file
my_file2.write("This is a new file created using 'w' mode.")
my_file2 = open("myfile2.txt", "r")  # Open the file for reading
my_file2.close()
#print(my_file2.read())