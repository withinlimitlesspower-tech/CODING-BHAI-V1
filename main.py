"""
🚀 CODEBHAI - Main Application Server
Run this file to start the CodeBhai AI Coding Assistant
"""
import traceback
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from config import HOST, PORT, SYSTEM_PROMPT
from database import db
from github_manager import github_manager
from deepseek_ai import ai_client
from utils import extract_project_files, has_github_push_command, get_error_message
from web_ui import HTML_TEMPLATE

# ==================== FASTAPI APP ====================
app = FastAPI(
    title="CodeBhai - AI Coding Assistant",
    description="Professional AI coding assistant powered by DeepSeek V4",
    version="2.0.0",
    docs_url="/docs"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== ROUTES ====================

@app.get("/", response_class=HTMLResponse)
async def home():
    """Serve the main web interface"""
    return HTML_TEMPLATE


@app.post("/api/chat")
async def chat_endpoint(request: Request):
    """Handle chat messages and return AI response"""
    try:
        data = await request.json()
        chat_id = data.get("chat_id", "default")
        user_message = data.get("message", "").strip()
        
        if not user_message:
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Save user message
        db.add_message(chat_id, "user", user_message)
        
        # Get chat history for context
        history = db.get_chat_history(chat_id)
        
        # Generate AI response
        ai_response = await ai_client.generate_response(
            messages=history,
            system_prompt=SYSTEM_PROMPT
        )
        
        # Save AI response
        db.add_message(chat_id, "assistant", ai_response)
        
        # Check if response contains project files
        files = extract_project_files(ai_response)
        has_files = len(files) > 0
        
        if has_files:
            # Create project automatically
            project_name = data.get("project_name", f"Project-{chat_id}")
            db.create_project(project_name, "Auto-generated from chat", files)
        
        # Check for GitHub push intent
        if has_github_push_command(user_message) and github_manager:
            return JSONResponse({
                "response": ai_response,
                "has_files": has_files,
                "suggest_github_push": True,
                "file_count": len(files)
            })
        
        return JSONResponse({
            "response": ai_response,
            "has_files": has_files,
            "file_count": len(files)
        })
        
    except HTTPException:
        raise
    except Exception as e:
        error_msg = get_error_message(e)
        return JSONResponse(
            status_code=500,
            content={"response": f"❌ {error_msg}", "has_files": False}
        )


@app.post("/api/push-to-github")
async def push_to_github_endpoint(request: Request):
    """Push generated code to GitHub"""
    if not github_manager:
        raise HTTPException(status_code=400, detail="GitHub integration not configured")
    
    try:
        data = await request.json()
        chat_id = data.get("chat_id", "default")
        repo_name = data.get("repo_name", "").strip()
        
        if not repo_name:
            raise HTTPException(status_code=400, detail="Repository name required")
        
        # Get last AI response with files
        history = db.get_chat_history(chat_id)
        if not history:
            raise HTTPException(status_code=404, detail="No chat history found")
        
        last_ai_message = None
        for msg in reversed(history):
            if msg["role"] == "assistant":
                last_ai_message = msg["content"]
                break
        
        if not last_ai_message:
            raise HTTPException(status_code=404, detail="No AI response found")
        
        files = extract_project_files(last_ai_message)
        if not files:
            raise HTTPException(status_code=400, detail="No project files found in last response")
        
        # Create repository and push files
        repo_info = await github_manager.create_repository(repo_name)
        push_result = await github_manager.push_files_to_repo(
            repo_info["full_name"],
            files,
            f"CodeBhai: Generated {repo_name} project"
        )
        
        # Update project in database
        projects = db.get_all_projects()
        if projects:
            latest_project = projects[0]
            db.update_project(latest_project["id"], {
                "repo_url": push_result["repo_url"],
                "status": "pushed"
            })
        
        return JSONResponse({
            "repo_url": push_result["repo_url"],
            "files_pushed": push_result["files_pushed"],
            "status": "success"
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=get_error_message(e))


@app.get("/api/chats")
async def get_chats():
    """Get all chat sessions for sidebar"""
    try:
        chats = db.get_all_chats()
        return JSONResponse({"chats": chats})
    except Exception as e:
        return JSONResponse({"chats": [], "error": str(e)})


@app.get("/api/chats/{chat_id}/messages")
async def get_chat_messages(chat_id: str):
    """Get messages for a specific chat"""
    try:
        history = db.get_chat_history(chat_id)
        # Mark the chat as requiring system prompt
        full_messages = []
        if history:
            full_messages.extend(history)
        
        return JSONResponse({"messages": full_messages})
    except Exception as e:
        return JSONResponse({"messages": [], "error": str(e)})


@app.delete("/api/chats/{chat_id}")
async def delete_chat(chat_id: str):
    """Delete a chat session"""
    try:
        db.delete_chat(chat_id)
        return JSONResponse({"status": "deleted"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/chats/{chat_id}/clear")
async def clear_chat(chat_id: str):
    """Clear messages in a chat without deleting it"""
    try:
        db.delete_chat(chat_id)
        db.create_chat_session(chat_id)
        return JSONResponse({"status": "cleared"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/projects")
async def get_projects():
    """Get all generated projects"""
    try:
        projects = db.get_all_projects()
        return JSONResponse({"projects": projects})
    except Exception as e:
        return JSONResponse({"projects": [], "error": str(e)})


@app.get("/api/model-info")
async def get_model_info():
    """Get information about the AI model"""
    return JSONResponse(ai_client.get_model_info())


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model": "deepseek-chat (V4)",
        "github_connected": github_manager is not None
    }


# ==================== STARTUP EVENT ====================
@app.on_event("startup")
async def startup_event():
    """Check configuration on startup"""
    print("=" * 60)
    print("🚀 CodeBhai AI Coding Assistant Starting...")
    print("=" * 60)
    
    # Check DeepSeek API
    if ai_client.api_key:
        print("✅ DeepSeek V4 API: Connected")
        print(f"   Model: {ai_client.model}")
    else:
        print("❌ DeepSeek API Key: Missing")
        print("   Add DEEPSEEK_API_KEY to environment variables")
    
    # Check GitHub
    if github_manager:
        print("✅ GitHub Integration: Ready")
        print(f"   Username: {github_manager.username}")
    else:
        print("⚠️  GitHub Integration: Not configured")
        print("   Set GITHUB_TOKEN and GITHUB_USERNAME to enable")
    
    print("=" * 60)
    print(f"🌐 Server running at http://{HOST}:{PORT}")
    print("📖 API Documentation: http://localhost:8080/docs")
    print("=" * 60)
    
    # Create default chat session
    db.create_chat_session("default")


# ==================== MAIN ====================
if __name__ == "__main__":
    uvicorn.run(
        app,
        host=HOST,
        port=PORT,
        log_level="info"
    )