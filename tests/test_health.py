import httpx


def test_health():
    #assert httpx.get("http://localhost:8000/health").text == '{"status":"ok"}'
    assert httpx.get("http://localhost:8000/health").status_code == 200