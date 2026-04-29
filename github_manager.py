from typing import Dict, List, Optional
import httpx
from config import GITHUB_API_BASE, GITHUB_TOKEN, GITHUB_USERNAME


class GitHubManager:
    """Professional GitHub integration manager"""
    
    def __init__(self):
        self.token = GITHUB_TOKEN
        self.username = GITHUB_USERNAME
        self.api_base = GITHUB_API_BASE
        self.headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "CodeBhai-AI-Assistant"
        }
    
    async def create_repository(self, name: str, description: str = "Created by CodeBhai AI", 
                                private: bool = False) -> Dict:
        """Create a new GitHub repository"""
        if not self.token or not self.username:
            raise ValueError("GitHub credentials not configured")
        
        url = f"{self.api_base}/user/repos"
        payload = {
            "name": name,
            "description": description,
            "private": private,
            "auto_init": True,
            "has_issues": True,
            "has_projects": True,
            "has_wiki": True
        }
        
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(url, headers=self.headers, json=payload)
            
            # Handle repository already exists
            if response.status_code == 422:
                from datetime import datetime
                payload["name"] = f"{name}-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
                response = await client.post(url, headers=self.headers, json=payload)
            
            response.raise_for_status()
            repo_data = response.json()
            
            return {
                "id": repo_data["id"],
                "name": repo_data["name"],
                "full_name": repo_data["full_name"],
                "html_url": repo_data["html_url"],
                "clone_url": repo_data["clone_url"],
                "default_branch": repo_data.get("default_branch", "main")
            }
    
    async def push_files_to_repo(self, repo_full_name: str, files: Dict[str, str], 
                                 commit_message: str = "CodeBhai: Initial commit") -> Dict:
        """Push multiple files to a GitHub repository"""
        if not files:
            raise ValueError("No files to push")
        
        async with httpx.AsyncClient(timeout=90) as client:
            # Get repository info
            repo_url = f"{self.api_base}/repos/{repo_full_name}"
            repo_resp = await client.get(repo_url, headers=self.headers)
            repo_resp.raise_for_status()
            repo_data = repo_resp.json()
            default_branch = repo_data.get("default_branch", "main")
            
            # Get latest commit SHA
            ref_url = f"{self.api_base}/repos/{repo_full_name}/git/ref/heads/{default_branch}"
            ref_resp = await client.get(ref_url, headers=self.headers)
            ref_resp.raise_for_status()
            ref_data = ref_resp.json()
            base_sha = ref_data.get("object", {}).get("sha")
            
            if not base_sha:
                # Empty repo - get it from repo data
                base_sha = repo_data.get("sha")
                if not base_sha:
                    raise ValueError("Could not find base commit SHA")
            
            # Get base tree SHA
            commit_url = f"{self.api_base}/repos/{repo_full_name}/git/commits/{base_sha}"
            commit_resp = await client.get(commit_url, headers=self.headers)
            commit_resp.raise_for_status()
            base_tree_sha = commit_resp.json()["tree"]["sha"]
            
            # Create blobs for each file
            tree_items = []
            for file_path, content in files.items():
                # Create blob
                blob_url = f"{self.api_base}/repos/{repo_full_name}/git/blobs"
                blob_payload = {
                    "content": content,
                    "encoding": "utf-8"
                }
                blob_resp = await client.post(blob_url, headers=self.headers, json=blob_payload)
                blob_resp.raise_for_status()
                blob_sha = blob_resp.json()["sha"]
                
                tree_items.append({
                    "path": file_path,
                    "mode": "100644",
                    "type": "blob",
                    "sha": blob_sha
                })
            
            # Create new tree
            tree_url = f"{self.api_base}/repos/{repo_full_name}/git/trees"
            tree_payload = {
                "base_tree": base_tree_sha,
                "tree": tree_items
            }
            tree_resp = await client.post(tree_url, headers=self.headers, json=tree_payload)
            tree_resp.raise_for_status()
            new_tree_sha = tree_resp.json()["sha"]
            
            # Create commit
            commit_create_url = f"{self.api_base}/repos/{repo_full_name}/git/commits"
            commit_payload = {
                "message": commit_message,
                "tree": new_tree_sha,
                "parents": [base_sha]
            }
            commit_create_resp = await client.post(commit_create_url, headers=self.headers, json=commit_payload)
            commit_create_resp.raise_for_status()
            new_commit_sha = commit_create_resp.json()["sha"]
            
            # Update reference
            update_ref_payload = {"sha": new_commit_sha, "force": False}
            await client.patch(ref_url, headers=self.headers, json=update_ref_payload)
            
            return {
                "status": "success",
                "files_pushed": len(files),
                "commit_sha": new_commit_sha,
                "repo_url": f"https://github.com/{repo_full_name}",
                "branch": default_branch
            }
    
    async def repository_exists(self, repo_full_name: str) -> bool:
        """Check if a repository exists"""
        try:
            url = f"{self.api_base}/repos/{repo_full_name}"
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(url, headers=self.headers)
                return response.status_code == 200
        except:
            return False


# Global GitHub manager instance
github_manager = GitHubManager() if GITHUB_TOKEN and GITHUB_USERNAME else None