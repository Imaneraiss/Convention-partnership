def test_crud_convention(client, auth_token_charge):
    # 1. CREATE
    response_create = client.post(
        "/api/conventions",
        json={
            "intitule": "Convention Test CRUD",
            "signataire_um5": "President UM5",
            "date_signature": "2025-01-01"  # <-- AJOUTÉ ICI
        },
        headers={"Authorization": f"Bearer {auth_token_charge}"}
    )
    assert response_create.status_code in [200, 201], response_create.json()
    convention_id = response_create.json()["id"]

    # 2. READ
    response_read = client.get(
        f"/api/conventions/{convention_id}",
        headers={"Authorization": f"Bearer {auth_token_charge}"}
    )
    assert response_read.status_code == 200
    assert response_read.json()["intitule"] == "Convention Test CRUD"

    # 3. UPDATE
    response_update = client.put(
        f"/api/conventions/{convention_id}",
        json={"intitule": "Convention Modifiée"},
        headers={"Authorization": f"Bearer {auth_token_charge}"}
    )
    assert response_update.status_code == 200

    # 4. DELETE
    response_delete = client.delete(
        f"/api/conventions/{convention_id}",
        headers={"Authorization": f"Bearer {auth_token_charge}"}
    )
    assert response_delete.status_code in [200, 204]