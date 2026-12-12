import subprocess
import json

f = open("decrypted_dropbox_token.json", "r")
jsondata = json.loads(f.read())
appkey = jsondata["appKey"]
appsecret = jsondata["appSecret"]
command = "https://www.dropbox.com/oauth2/authorize?client_id="+ appkey +"&response_type=code&token_access_type=offline"
print("COPY AND PASTE THIS TO A BROWSER TO GET AUTHORIZATION CODE")
print(command)
authorization_code = input("authorization code: ")
command = "curl https://api.dropboxapi.com/oauth2/token -d code="+authorization_code+" -d grant_type=authorization_code -u " +appkey+":"+appsecret
subprocess.call(command, shell=True)