import os, re
x= os.listdir('/input')[0]
print(sum(map(int, re.findall(r'took=(\d+)ms', open('/input/' + x).read()))), file = open('/output/' + x[:-2]+'out','w'))
