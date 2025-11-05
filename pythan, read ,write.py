f = open("file.text","w")
text = f.write("ok google")
print(text)
f.close()

m = open("file.text","+br")
text = m.read()
print(text)
m.close