from app import app, add


def ShouldReturn_5():
    assert add(2, 3) == 5


def test_home():
    client = app.test_client()          # un faux navigateur fourni par Flask
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Hello CI/CD !"


def test_health():
    # À TOI : appelle /health et vérifie
    #   1) que le code HTTP est 200
    #   2) que le JSON contient status == "ok"
    pass