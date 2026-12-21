import os
import re
file = os.listdir('/input')[0]
print(sum(map(int, re.findall('took=(\d+)ms', open('/input/' + file).read()))), file = open('/output/' + file[:-2] + 'out', 'w'))