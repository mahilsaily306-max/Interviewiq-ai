import io


PDF_HEADER = b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [] /Count 0 >>\nendobj\nxref\n0 3\n0000000000 65535 f \n0000000009 00000 n \n0000000058 00000 n \ntrailer\n<< /Size 3 /Root 1 0 R >>\nstartxref\n114\n%%%%EOF"


def test_resume_upload_no_auth(client):
    resp = client.post("/resume/api/upload")
    assert resp.status_code == 401


def test_resume_upload_no_file(client, auth_headers):
    resp = client.post("/resume/api/upload", headers=auth_headers)
    assert resp.status_code == 400


def test_resume_upload_valid_file(client, auth_headers):
    data = {"file": (io.BytesIO(b"hello world"), "test.txt")}
    resp = client.post("/resume/api/upload", headers=auth_headers, data=data, content_type="multipart/form-data")
    assert resp.status_code == 201
    assert resp.get_json()["original_filename"] == "test.txt"


def test_resume_upload_pdf(client, auth_headers, monkeypatch):
    monkeypatch.setattr("app.modules.resume.service.extract_text", lambda p: "parsed pdf text")
    data = {"file": (io.BytesIO(PDF_HEADER), "resume.pdf")}
    resp = client.post("/resume/api/upload", headers=auth_headers, data=data, content_type="multipart/form-data")
    assert resp.status_code == 201


def test_resume_upload_invalid_extension(client, auth_headers):
    data = {"file": (io.BytesIO(b"bad"), "evil.exe")}
    resp = client.post("/resume/api/upload", headers=auth_headers, data=data, content_type="multipart/form-data")
    assert resp.status_code == 400


def test_resume_list_empty(client, auth_headers):
    resp = client.get("/resume/api/list", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_resume_list_after_upload(client, auth_headers):
    data = {"file": (io.BytesIO(b"test"), "test.txt")}
    client.post("/resume/api/upload", headers=auth_headers, data=data, content_type="multipart/form-data")
    resp = client.get("/resume/api/list", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.get_json()) == 1


def test_resume_upload_duplicate(client, auth_headers):
    data1 = {"file": (io.BytesIO(b"dup"), "dup.txt")}
    data2 = {"file": (io.BytesIO(b"dup"), "dup.txt")}
    resp1 = client.post("/resume/api/upload", headers=auth_headers, data=data1, content_type="multipart/form-data")
    resp2 = client.post("/resume/api/upload", headers=auth_headers, data=data2, content_type="multipart/form-data")
    assert resp1.status_code == 201
    assert resp2.status_code == 201
