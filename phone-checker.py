import requests

results = ["00989100000000"]
finded = []
    
print(f"\nLen Of Phones:{len(results)}")

for result in results:
    print(f"Attemping:{result}")
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.122 Safari/537.36"
    user_agent_tpl = (user_agent)
    header = {'Accept-Encoding': 'gzip, deflate',
        'Accept-Language': 'en-US,en;q=0.8',
        'Connection': 'keep-alive',
        'Content-Length': '0',
        'Host': 'www.instagram.com',
        'Origin': 'https://www.instagram.com',
        'Referer': 'https://www.instagram.com/',
        'User-Agent': user_agent_tpl,
        'X-Instagram-AJAX': '1',
        'X-Requested-With': 'XMLHttpRequest'}
    del header['Host']
    del header['Origin']
    del header['X-Instagram-AJAX']
    del header['X-Requested-With']

    session = requests.Session()
    session.cookies.update({'sessionid': '', 'mid': '', 'ig_pr': '1',
        'ig_vw': '1920', 'ig_cb': '1', 'csrftoken': '',
        's_network': '', 'ds_user_id': ''})
    session.headers.update(header)
    session.request = session.request
    session.get('https://www.instagram.com/')
    csrf_token = session.cookies.get_dict()['csrftoken']
    session.headers.update({'X-CSRFToken': csrf_token})
    print(f"Getting CSRF Token:{csrf_token}")
    r = requests.Session()
    r.headers = {'user-agent': user_agent}
    r.headers.update({'X-CSRFToken': csrf_token})
    data = {"email_or_username":result}
    req = r.post("https://www.instagram.com/accounts/account_recovery_send_ajax/",data=data)
    with open("test.txt", "w") as f:
        f.write(req.text)
    if req.text.find("We sent an self.email to")>=0:
        print(f"Finded : {result}")
        finded.append(result)
    elif req.text.find("password")>=0:
        print(f"Finded : {result}")
        finded.append(result)
    elif req.text.find("sent")>=0:
        print(f"Finded : {result}")
        finded.append(result)
        
print(finded)
