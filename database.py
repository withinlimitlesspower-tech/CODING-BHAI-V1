from datetime import datetime
from typing import Dict, List, Any, Optional


class ChatDatabase:
    """In-memory database for managing chat sessions and projects"""
    
    def __init__(self):
        self.chats: Dict[str, List[Dict[str, Any]]] = {}
        self.projects: Dict[int, Dict[str, Any]] = {}
        self.chat_metadata: Dict[str, Dict[str, Any]] = {}
        self.project_counter = 0
    
    def create_chat_session(self, chat_id: str = None) -> str:
        """Create a new chat session"""
        if not chat_id:
            chat_id = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        if chat_id not in self.chats:
            self.chats[chat_id] = []
            self.chat_metadata[chat_id] = {
                "created_at": datetime.now().isoformat(),
                "message_count": 0,
                "preview": "New Chat",
                "last_updated": datetime.now().isoformat()
            }
        return chat_id
    
    def add_message(self, chat_id: str, role: str, content: str) -> Dict[str, Any]:
        """Add message to a chat session"""
        if chat_id not in self.chats:
            self.create_chat_session(chat_id)
        
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "message_id": len(self.chats[chat_id]) + 1
        }
        
        self.chats[chat_id].append(message)
        self.chat_metadata[chat_id]["message_count"] = len(self.chats[chat_id])
        self.chat_metadata[chat_id]["last_updated"] = datetime.now().isoformat()
        
        # Update preview with first user message
        if role == "user" and self.chat_metadata[chat_id]["preview"] == "New Chat":
            self.chat_metadata[chat_id]["preview"] = content[:50] + ("..." if len(content) > 50 else "")
        
        return message
    
    def get_chat_history(self, chat_id: str, limit: int = 50) -> List[Dict[str, str]]:
        """Get formatted chat history for AI API"""
        if chat_id not in self.chats:
            return []
        
        messages = self.chats[chat_id][-limit:]
        return [{"role": msg["role"], "content": msg["content"]} for msg in messages]
    
    def get_all_chats(self) -> List[Dict[str, Any]]:
        """Get all chat sessions for sidebar"""
        chat_list = []
        for chat_id, metadata in self.chat_metadata.items():
            chat_list.append({
                "id": chat_id,
                "preview": metadata["preview"],
                "message_count": metadata["message_count"],
                "created_at": metadata["created_at"],
                "last_updated": metadata["last_updated"]
            })
        
        # Sort by last updated
        chat_list.sort(key=lambda x: x["last_updated"], reverse=True)
        return chat_list
    
    def delete_chat(self, chat_id: str) -> bool:
        """Delete a chat session"""
        if chat_id in self.chats:
            del self.chats[chat_id]
        if chat_id in self.chat_metadata:
            del self.chat_metadata[chat_id]
        return True
    
    def create_project(self, name: str, description: str = "", files: Dict[str, str] = None) -> Dict[str, Any]:
        """Create a new project"""
        self.project_counter += 1
        project = {
            "id": self.project_counter,
            "name": name,
            "description": description,
            "files": files or {},
            "repo_url": None,
            "created_at": datetime.now().isoformat(),
            "status": "created"
        }
        self.projects[self.project_counter] = project
        return project
    
    def get_project(self, project_id: int) -> Optional[Dict[str, Any]]:
        """Get project by ID"""
        return self.projects.get(project_id)
    
    def get_all_projects(self) -> List[Dict[str, Any]]:
        """Get all projects"""
        projects_list = []
        for project_id, project in self.projects.items():
            projects_list.append({
                "id": project["id"],
                "name": project["name"],
                "description": project["description"],
                "file_count": len(project["files"]),
                "repo_url": project["repo_url"],
                "created_at": project["created_at"],
                "status": project["status"]
            })
        return sorted(projects_list, key=lambda x: x["created_at"], reverse=True)
    
    def update_project(self, project_id: int, updates: Dict[str, Any]) -> bool:
        """Update project details"""
        if project_id in self.projects:
            self.projects[project_id].update(updates)
            return True
        return False


# Global database instance
db = ChatDatabase()