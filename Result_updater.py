marks= {
    "Yash": int(input("Enter Marks for yash: ")),
    "Renuka" : int(input("Enter Marks for renuka: ")),
    "Akshay" : int(input("Enter Marks for akshay: "))
}
print (marks)

print ("updateing...")

marks.update({
    "Yash" : int(input("Enter updated Marks for yash: ")),
    "Renuka" : int(input("Enter updated marks for renuka Marks : ")),
    "Akshay" : int(input("Enter updated marks for akshay Marks: "))
})
print (marks)
