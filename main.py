import os
import re
file, = os.listdir('/input')
print(sum(map(int, re.findall('ok=(\d+)ms', open('/input/' + file).read()))), file = open('/output/' + file[:-2] + 'out', 'w'))