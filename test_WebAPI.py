from ReqresAPI import ReqresAPI
from ReqresPage import ReqresPage

def test_create_user(client):
    rapi = ReqresAPI(client)
    rapi.date()
    rapi.email()
    rapi.token()
    rapi.GET()


def test_web_check_user(browser, client):
    repage = ReqresPage(browser)
    repage.open()
    repage.reqres()
    repage.source()