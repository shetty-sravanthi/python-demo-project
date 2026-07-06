#f=open("C:\\Users\\saile\\OneDrive\\Documents\\Sravanthi\\writedemo.txt","a")
#f.write('Whats 2up there' + '\n')
#f.close()

f=open("C:\\Users\\saile\\OneDrive\\Documents\\Sravanthi\\writedemo.txt","w")
l=[33,6,876,356,566]
for i in l:
    f.write(str(i)+"\n")
f.close()