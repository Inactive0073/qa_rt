from src.models.dog_api import DogApiClient

def test_random_image_success_chain(client: DogApiClient):
    (client
        .random_image()
        .should_be_success()
        .should_have_message_url()
    )
    msg: str = client.json()["message"]
    assert msg.startswith("https://")
    assert msg.lower().endswith((".jpg", ".jpeg", ".png")) or "/breeds/" in msg

def test_breed_list_and_boxer_image(client: DogApiClient):
    (client
        .breed_list()
        .should_be_success()
     )
    breeds = client.json()["message"]
    assert "boxer" in breeds, "Expected 'boxer' in breed list"
    (client
        .breed_random_image("boxer")
        .should_be_success()
        .should_have_message_url()
    )
    assert "/boxer/" in client.json()["message"]

def test_invalid_breed_returns_error(client: DogApiClient):
    (client
        .breed_random_image("invalid_breed")
        .should_be_not_found()
    )
    assert "Breed not found" in (client.json() or {}).get("message", "")
