def test_login_success(client, charge_user):
    response = client.post(
        "/api/auth/login",
        json={"email": "charge@um5.ac.ma", "mot_de_passe": "password123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password(client, charge_user):
    response = client.post(
        "/api/auth/login",
        json={"email": "charge@um5.ac.ma", "mot_de_passe": "wrongpassword"}
    )
    assert response.status_code == 401

def test_login_unknown_user(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "inconnu@um5.ac.ma", "mot_de_passe": "password123"}
    )
    assert response.status_code == 401