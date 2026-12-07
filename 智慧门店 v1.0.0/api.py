import requests
import json


def get_tack(zh, mm):
    url = "http://api.nlecloud.com/Users/Login"
    data = {
        "Account": zh,
        "Password": mm
    }
    req = requests.post(url, data=data)
    return req.json()["ResultObj"]["AccessToken"]


def zh(zh, mm):
    url = "http://api.nlecloud.com/Users/Login"
    data = {
        "Account": zh,
        "Password": mm
    }
    req = requests.post(url, data=data)
    return req.json()["Status"]


def get_pd(tok, ID):
    url = "http://api.nlecloud.com/Devices/" + ID + "?AccessToken=" + tok
    req = requests.get(url)
    return req.json()["Status"]


def get_pd_cgq(tag, tok, ID):
    url = "http://api.nlecloud.com/devices/" + ID + "/Sensors/" + tag + "?AccessToken=" + tok
    req = requests.get(url)
    return req.json()["ResultObj"]


def get_cgq(tag, tok, ID):
    url = "http://api.nlecloud.com/devices/" + ID + "/sensors/" + tag + "?AccessToken=" + tok
    req = requests.get(url)
    return req.json()["ResultObj"]["Value"]


def set_Onck(tok, ID, tag, kz):
    url = "http://api.nlecloud.com/Cmds?deviceId=" + ID + "&apiTag=" + tag + "&AccessToken=" + tok
    ON = json.dumps(kz)
    res = requests.post(url, json=ON)
    return res.json()
