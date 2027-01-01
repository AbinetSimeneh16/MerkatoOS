from app.models import Business
def test_active_member_can_access_business(
    client,
    test_business,
    test_membership,
):
    response = client.get(
        f"/businesses/{test_business.id}"
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Test Shop"


def test_user_without_membership_cannot_access_business(
    client,
    test_business,
):
    response = client.get(
        f"/businesses/{test_business.id}"
    )

    assert response.status_code == 403


def test_inactive_membership_cannot_access_business(
    client,
    test_business,
    test_membership,
    db_session,
):
    test_membership.is_active = False
    db_session.commit()

    response = client.get(
        f"/businesses/{test_business.id}"
    )

    assert response.status_code == 403


def test_inactive_business_cannot_be_accessed(
    client,
    test_business,
    test_membership,
    db_session,
):
    test_business.is_active = False
    db_session.commit()

    response = client.get(
        f"/businesses/{test_business.id}"
    )

    assert response.status_code == 403
def test_user_cannot_access_another_business(
    client,
    db_session,
    test_user,
    test_membership,
):
    another_business = Business(
        name="Another Shop",
        business_type="Retail",
    )

    db_session.add(another_business)
    db_session.commit()
    db_session.refresh(another_business)

    response = client.get(
        f"/businesses/{another_business.id}"
    )

    assert response.status_code == 403