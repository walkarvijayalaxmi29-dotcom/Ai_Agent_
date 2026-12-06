from fastapi import FastAPI
app = FastAPI(title="Student Services AI API")
@app.get("/")
def home():
    return {"message": "Student Services AI is running"}
@app.get("/courses")
def courses():
    return {"courses": ["MCA", "BCA", "MBA"]}