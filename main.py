from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline

class NewsRequest(BaseModel):
    text: str

class FinancialSentimentModel:
    def __init__(self):
        self._analyzer = None
        self._model_name = "ProsusAI/finbert"
        self.is_ready = False
        self._load_model()

    def _load_model(self):
        print(f"Đang tải cấu trúc mô hình {self._model_name}...")
        try:
            self._analyzer = pipeline("text-classification", model=self._model_name)
            self.is_ready = True
            print("Khởi động mô hình AI thành công!")
        except Exception as e:
            self.is_ready = False
            print(f"Lỗi khi tải cấu trúc mô hình: {e}")

    def get_model_info(self) -> str:
        return self._model_name
    
    def predict(self, text: str) -> dict:
        if not self.is_ready or not self._analyzer:
            raise RuntimeError("Hệ thống AI chưa sẵn sàng!")
        
        result = self._analyzer(text)[0]
        return {
            "sentiment": result["label"].upper(),
            "confidence_score": round(float(result["score"]), 4)
        }

ai_model = FinancialSentimentModel()

app = FastAPI(
    title="Financial Sentiment API",
    description="API phân tích cảm xúc tin tức tài chính.",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "message": "Chào mừng đến với API Phân tích cảm xúc Tài chính!",
        "model_used": ai_model.get_model_info() 
    }

@app.get("/health")
async def health_check():
    if ai_model.is_ready:
        return {"status": "ok", "message": "Model đang hoạt động tốt"}
    raise HTTPException(status_code=503, detail="Hệ thống chưa sẵn sàng.")

@app.post("/predict")
async def predict_sentiment(request: NewsRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Văn bản đầu vào không được để trống!")
    try:
        result_dict = ai_model.predict(request.text)
        return {
            "input_text": request.text,
            **result_dict
        }
    except RuntimeError as re:
        raise HTTPException(status_code=503, detail=str(re))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống trong quá trình suy luận: {str(e)}")