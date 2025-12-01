# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from db import get_connection

app = FastAPI()

# 🔹 CORS 설정 (React가 다른 포트에서 호출할 수 있게)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],  # 필요에 따라 수정
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "FastAPI + MySQL + React"}


# 🔹 1) 구 리스트 API
@app.get("/")
def get_all_gu():
    conn = get_connection()
    if conn is None:
        raise HTTPException(status_code=500, detail="DB connection failed")

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT gu_id, gu_name FROM seoul_gu ORDER BY gu_name")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


# 🔹 2) 선택된 구의 동 리스트 API
@app.get("/api/dong")
def get_dong_by_gu(gu: str):
    conn = get_connection()
    if conn is None:
        raise HTTPException(status_code=500, detail="DB connection failed")

    cursor = conn.cursor(dictionary=True)
    sql = """
        SELECT d.dong_id, d.dong_name
        FROM seoul_dong d
        JOIN seoul_gu g ON d.gu_id = g.gu_id
        WHERE g.gu_name = %s
        ORDER BY d.dong_name
    """
    cursor.execute(sql, (gu,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows
