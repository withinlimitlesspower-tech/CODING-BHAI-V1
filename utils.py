import re
from typing import Dict, List, Optional
from datetime import datetime


def extract_project_files(content: str) -> Dict[str, str]:
    """Extract project files from AI response using ###FILE: format"""
    files = {}
    
    # Primary pattern: ###FILE: filename.ext### [code] ###END_FILE###
    pattern = r'###FILE:\s*(.+?)###\s*(.*?)###END_FILE###'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for filename, code in matches:
        filename = filename.strip()
        code = code.strip()
        if filename and code:
            files[filename] = code
    
    # Alternative pattern: Markdown code blocks with file comments
    if not files:
        alt_pattern = r'```(\w+)\s*#\s*([^\n]+)\n(.*?)```'
        alt_matches = re.findall(alt_pattern, content, re.DOTALL)
        for lang, filename, code in alt_matches:
            if filename.strip() and code.strip():
                files[filename.strip()] = code.strip()
    
    return files


def has_github_push_command(text: str) -> bool:
    """Check if user wants to push to GitHub"""
    keywords = [
        "github pe push karo",
        "push to github",
        "github push",
        "repo banao",
        "create repo",
        "github repo"
    ]
    
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in keywords)


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for GitHub"""
    # Remove invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Remove leading/trailing spaces and dots
    filename = filename.strip('. ')
    # Replace spaces with underscores
    filename = filename.replace(' ', '_')
    return filename


def format_timestamp(timestamp: str) -> str:
    """Format timestamp for display"""
    try:
        dt = datetime.fromisoformat(timestamp)
        now = datetime.now()
        diff = now - dt
        
        if diff.days == 0:
            if diff.seconds < 3600:
                mins = diff.seconds // 60
                return f"{mins}m ago" if mins > 0 else "just now"
            else:
                hours = diff.seconds // 3600
                return f"{hours}h ago"
        elif diff.days == 1:
            return "Yesterday"
        elif diff.days < 7:
            return f"{diff.days}d ago"
        else:
            return dt.strftime("%b %d, %Y")
    except:
        return timestamp


def code_block_syntax_highlighting(code: str, language: str = "python") -> str:
    """Basic syntax highlighting markers (can be extended)"""
    # Add CSS classes for potential highlighting
    keywords = ["def", "class", "import", "from", "async", "await", "return", "if", "else", "for", "while"]
    
    highlighted = code
    for keyword in keywords:
        pattern = r'\b(' + keyword + r')\b'
        highlighted = re.sub(pattern, r'<span class="keyword">\1</span>', highlighted)
    
    return highlighted


def format_project_structure(files: Dict[str, str]) -> str:
    """Format project files for display"""
    structure = "📁 Project Files:\n"
    
    for filepath, content in files.items():
        lines = content.count('\n') + 1
        size = len(content)
        structure += f"  📄 {filepath} ({lines} lines, {size}B)\n"
    
    return structure


def get_error_message(error: Exception) -> str:
    """Get user-friendly error message"""
    error_messages = {
        "API key": "🔑 API key missing or invalid. Check your Replit Secrets.",
        "timeout": "⏰ Request timeout. The server is taking too long to respond.",
        "connection": "🌐 Connection error. Please check your internet connection.",
        "rate limit": "⏳ Rate limit reached. Please wait a moment before trying again.",
        "auth": "🔒 Authentication failed. Please check your credentials."
    }
    
    error_str = str(error).lower()
    for key, message in error_messages.items():
        if key in error_str:
            return message
    
    return f"❌ Error: {str(error)}"