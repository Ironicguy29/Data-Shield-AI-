"""
LLM Integration Service
Integrates with OpenAI and Claude APIs
"""

import os
from typing import Dict, Any, Optional, List
import asyncio
from openai import AsyncOpenAI
from anthropic import AsyncAnthropic


class LLMIntegrationService:
    """Integration with OpenAI and Claude LLM APIs"""
    
    def __init__(self):
        """Initialize LLM clients"""
        self.openai_client = None
        self.anthropic_client = None
        
        # Initialize OpenAI if API key is available
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key and not openai_key.startswith("sk-your"):
            self.openai_client = AsyncOpenAI(api_key=openai_key)
        
        # Initialize Anthropic if API key is available
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        if anthropic_key and not anthropic_key.startswith("sk-ant-your"):
            self.anthropic_client = AsyncAnthropic(api_key=anthropic_key)
    
    async def process(
        self,
        masked_prompt: str,
        provider: str = "openai",
        model: Optional[str] = None,
        sanitized_embeddings: Optional[Dict[str, Any]] = None,
        max_tokens: int = 4096,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """
        Process prompt through LLM with privacy protection
        
        Args:
            masked_prompt: Privacy-protected prompt
            provider: LLM provider (openai or anthropic)
            model: Specific model to use
            sanitized_embeddings: Sanitized embeddings (if applicable)
            max_tokens: Maximum tokens for response
            temperature: Temperature setting
            
        Returns:
            LLM response and metadata
        """
        if provider == "openai":
            return await self._process_openai(masked_prompt, model, max_tokens, temperature)
        elif provider == "anthropic":
            return await self._process_anthropic(masked_prompt, model, max_tokens, temperature)
        else:
            raise ValueError(f"Unsupported provider: {provider}")
    
    async def _process_openai(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: int = 4096,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """
        Process through OpenAI API
        
        Args:
            prompt: Input prompt (already masked)
            model: Model to use
            max_tokens: Maximum tokens
            temperature: Temperature setting
            
        Returns:
            Response and metadata
        """
        if not self.openai_client:
            # Return mock response for demo
            return {
                "response": f"[DEMO MODE - OpenAI] Response to masked prompt. Original prompt was protected by DataShield LLM.",
                "provider": "openai",
                "model": model or "gpt-4-turbo-preview",
                "tokens_used": 100,
                "mock": True
            }
        
        try:
            # Use the specified model or default
            selected_model = model or "gpt-4-turbo-preview"
            
            # Call OpenAI API
            response = await self.openai_client.chat.completions.create(
                model=selected_model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant. Process user queries while being aware that sensitive information has been masked for privacy."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=temperature
            )
            
            return {
                "response": response.choices[0].message.content,
                "provider": "openai",
                "model": selected_model,
                "tokens_used": response.usage.total_tokens,
                "mock": False
            }
        
        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")
    
    async def _process_anthropic(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: int = 4096,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """
        Process through Anthropic Claude API
        
        Args:
            prompt: Input prompt (already masked)
            model: Model to use
            max_tokens: Maximum tokens
            temperature: Temperature setting
            
        Returns:
            Response and metadata
        """
        if not self.anthropic_client:
            # Return mock response for demo
            return {
                "response": f"[DEMO MODE - Claude] Response to masked prompt. Original prompt was protected by DataShield LLM.",
                "provider": "anthropic",
                "model": model or "claude-3-opus-20240229",
                "tokens_used": 100,
                "mock": True
            }
        
        try:
            # Use the specified model or default
            selected_model = model or "claude-3-opus-20240229"
            
            # Call Anthropic API
            response = await self.anthropic_client.messages.create(
                model=selected_model,
                max_tokens=max_tokens,
                temperature=temperature,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return {
                "response": response.content[0].text,
                "provider": "anthropic",
                "model": selected_model,
                "tokens_used": response.usage.input_tokens + response.usage.output_tokens,
                "mock": False
            }
        
        except Exception as e:
            raise Exception(f"Anthropic API error: {str(e)}")
    
    async def generate_embeddings(
        self,
        text: str,
        model: str = "text-embedding-3-small"
    ) -> List[float]:
        """
        Generate embeddings using OpenAI
        
        Args:
            text: Text to embed
            model: Embedding model to use
            
        Returns:
            Embedding vector
        """
        if not self.openai_client:
            # Return mock embeddings for demo
            return [0.1] * 1536  # Mock 1536-dimensional embedding
        
        try:
            response = await self.openai_client.embeddings.create(
                input=text,
                model=model
            )
            
            return response.data[0].embedding
        
        except Exception as e:
            raise Exception(f"Embedding generation error: {str(e)}")
