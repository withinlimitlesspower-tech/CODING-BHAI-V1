from typing import List, Dict, Optional
import httpx
import time
from config import (
    DEEPSEEK_API_KEY, 
    DEEPSEEK_API_URL, 
    DEEPSEEK_MODEL, 
    SYSTEM_PROMPT,
    DEFAULT_TEMPERATURE,
    MAX_TOKENS
)


class DeepSeekAI:
    """DeepSeek V4 AI Handler - Latest model integration"""
    
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.api_url = DEEPSEEK_API_URL
        self.model = DEEPSEEK_MODEL
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.retry_attempts = 3
        self.retry_delay = 2  # seconds
    
    async def generate_response(
        self, 
        messages: List[Dict[str, str]], 
        temperature: float = DEFAULT_TEMPERATURE,
        max_tokens: int = MAX_TOKENS,
        system_prompt: str = None
    ) -> str:
        """Generate AI response using DeepSeek V4"""
        
        if not self.api_key:
            raise Exception("DeepSeek API key not configured")
        
        # Prepare messages with system prompt
        full_messages = []
        if system_prompt:
            full_messages.append({"role": "system", "content": system_prompt})
        else:
            full_messages.append({"role": "system", "content": SYSTEM_PROMPT})
        
        full_messages.extend(messages)
        
        # API payload
        payload = {
            "model": self.model,
            "messages": full_messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "top_p": 0.95,
            "frequency_penalty": 0.1,
            "presence_penalty": 0.1,
            "stream": False
        }
        
        # Retry logic
        for attempt in range(self.retry_attempts):
            try:
                async with httpx.AsyncClient(timeout=120) as client:
                    response = await client.post(
                        self.api_url, 
                        headers=self.headers, 
                        json=payload
                    )
                    
                    # Handle rate limiting
                    if response.status_code == 429:
                        wait_time = int(response.headers.get("Retry-After", self.retry_delay))
                        await self._delay(wait_time)
                        continue
                    
                    response.raise_for_status()
                    data = response.json()
                    
                    if "choices" in data and len(data["choices"]) > 0:
                        return data["choices"][0]["message"]["content"]
                    else:
                        raise ValueError("Empty response from DeepSeek API")
                        
            except httpx.TimeoutException:
                if attempt == self.retry_attempts - 1:
                    raise Exception("⏰ DeepSeek API timeout. Please try again.")
                await self._delay(self.retry_delay * (attempt + 1))
                
            except httpx.HTTPStatusError as e:
                error_msg = f"API Error: {e.response.status_code}"
                try:
                    error_data = e.response.json()
                    if "error" in error_data:
                        error_msg += f" - {error_data['error'].get('message', '')}"
                except:
                    pass
                raise Exception(error_msg)
                
            except Exception as e:
                if attempt == self.retry_attempts - 1:
                    raise Exception(f"AI generation failed: {str(e)}")
                await self._delay(self.retry_delay)
        
        raise Exception("Failed to generate response after all retries")
    
    async def _delay(self, seconds: float):
        """Async delay helper"""
        import asyncio
        await asyncio.sleep(seconds)
    
    def get_model_info(self) -> Dict:
        """Get current model information"""
        return {
            "model": self.model,
            "version": "V4 (Latest)",
            "max_tokens": MAX_TOKENS,
            "temperature_range": "0.1 - 1.0",
            "features": [
                "Code Generation",
                "Project Architecture",
                "Debugging",
                "Best Practices",
                "Full Documentation"
            ]
        }


# Global AI instance
ai_client = DeepSeekAI()