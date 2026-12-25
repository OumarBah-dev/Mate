from app.services.dossier import departement_depuis_code_postal


def test_departement_metropole():
    assert departement_depuis_code_postal("31400") == "31"
    assert departement_depuis_code_postal("14000") == "14"


def test_departement_corse():
    assert departement_depuis_code_postal("20000") == "2A"  # Ajaccio
    assert departement_depuis_code_postal("20200") == "2B"  # Bastia


def test_departement_outre_mer():
    assert departement_depuis_code_postal("97400") == "974"  # La Réunion