from app import app

def test_home_page():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello! My first Jenkins SCM application is running." in response.data
