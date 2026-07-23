myurl = input('address: ')

# myurl = "http://www/naver.com/edit/page/7022"
# print(myurl)

fqdn = myurl.split('/')[2]
print(f"domain: {fqdn.split('.')[-1]}")