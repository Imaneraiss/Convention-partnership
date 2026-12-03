def test_charge_can_create_convention(client, auth_token_charge):
    response = client.post(
        "/api/conventions",
        json={
            "intitule": "Convention Test Charge",
            "signataire_um5": "UM5",
            "date_signature": "2025-01-01"  # <-- AJOUTÉ ICI
        },
        headers={"Authorization": f"Bearer {auth_token_charge}"}
    )
    assert response.status_code in [200, 201], response.json()

def test_sg_cannot_create_convention(client, auth_token_sg):
    response = client.post(
        "/api/conventions",
        json={
            "intitule": "Convention Test SG",
            "signataire_um5": "UM5",
            "date_signature": "2025-01-01"  # <-- AJOUTÉ ICI
        },
        headers={"Authorization": f"Bearer {auth_token_sg}"}
    )
    assert response.status_code == 403