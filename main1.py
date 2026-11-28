import os
f=open("digitalocean-cidr-ipv4.txt","r")
f1=open("azure-cidr-ipv4.txt","r")
b=f.readlines()
f.close()
a=f1.readlines()
f1.close()
print(a)
b1=[]
a1=[]
for i in a:
    a1.append(i.replace('\n', ''))
for i in b:
    b1.append(i.replace('\n', ''))
print(a1)
print(b1)
print("awdawd")
for i in a1:
    os.system("sipvicious_svmap"+" "+i)
for i in b1:
    os.system("sipvicious_svmap"+"  "+i)
