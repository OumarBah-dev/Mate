DOSSIER = {
    "langue": "fr",
    "ville": "Toulouse",
    "code_postal": "31400",
    "universite": "Université Toulouse III - Paul Sabatier",
    "formation": "Master Informatique",
    "annee_etude": 4,
    "titre_sejour_type": "carte_etudiant",
    "titre_sejour_expiration": "2027-09-30",
    "heures_job_semaine": 15,
}


def test_creer_puis_lire_un_dossier(client):
    reponse = client.post("/etudiants", json=DOSSIER)
    assert reponse.status_code == 201
    cree = reponse.json()
    assert cree["departement"] == "31"  # déduit du code postal

    reponse = client.get(f"/etudiants/{cree['id']}")
    assert reponse.status_code == 200
    assert reponse.json()["ville"] == "Toulouse"


def test_modifier_le_code_postal_change_le_departement(client):
    cree = client.post("/etudiants", json=DOSSIER).json()

    reponse = client.patch(
        f"/etudiants/{cree['id']}", json={"ville": "Caen", "code_postal": "14000"}
    )
    assert reponse.status_code == 200
    assert reponse.json()["departement"] == "14"
    assert reponse.json()["formation"] == "Master Informatique"  # pas touché


def test_supprimer_un_dossier(client):
    cree = client.post("/etudiants", json=DOSSIER).json()

    assert client.delete(f"/etudiants/{cree['id']}").status_code == 204
    assert client.get(f"/etudiants/{cree['id']}").status_code == 404


def test_code_postal_invalide_refuse(client):
    reponse = client.post("/etudiants", json={**DOSSIER, "code_postal": "314"})
    assert reponse.status_code == 422


def test_vider_un_champ_obligatoire_refuse(client):
    cree = client.post("/etudiants", json=DOSSIER).json()

    reponse = client.patch(f"/etudiants/{cree['id']}", json={"ville": None})
    assert reponse.status_code == 422