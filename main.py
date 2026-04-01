from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from generate_template import create_template

# 创建 FastAPI 应用实例
app = FastAPI(
    title="Template Generator API",
    description="Generate templates based on user tasks",
    version="1.0.0"
)

# 定义请求模型
class TaskRequest(BaseModel):
    user_task: str

# 定义响应模型
class TemplateResponse(BaseModel):
    template: str

# 创建 HTTP 端点
@app.post("/generate-template", response_model=TemplateResponse)
async def generate_template(request: TaskRequest):
    try:
        template = create_template(request.user_task)
        return TemplateResponse(template=template)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating template: {str(e)}")

# 添加 GET 方法返回 hello
@app.get("/")
async def root():
    return {"message": "hello"}

# 启动服务器
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

