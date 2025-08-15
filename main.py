num = int(input("Enter a number:"))
digs = len(str(num))
resnum = 0
tempnum = num
while tempnum >0:
    dig=tempnum%10
    resnum += dig**digs
    tempnum //= 0
if num == resnum:
       print(num,"is an Armstrong number")
else:
      print(num,"is an Armstrong number")
