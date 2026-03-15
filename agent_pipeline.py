import time
import re
import random
from typing import Dict, Any
from config import Config, init_llm

class AgentPipeline:
    """Orchestrates the synergetic workflow (Optimized to prevent Quota Exceeded errors)"""
    
    def __init__(self):
        self.llm = init_llm()
        self.provider = Config.LLM_PROVIDER
        
    def call_llm(self, system_prompt: str, user_prompt: str, model_name: str = "") -> str:
        """Make LLM API call with robust retry logic (Exponential Backoff)"""
        max_retries = 5
        base_delay = 5
        
        target_model = model_name or (Config.OPENAI_MODEL if self.provider == "openai" else Config.GEMINI_MODEL)
        
        for attempt in range(max_retries):
            try:
                if self.provider == "openai":
                    import openai
                    response = openai.chat.completions.create(
                        model=target_model,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        temperature=Config.TEMPERATURE,
                        max_tokens=Config.MAX_TOKENS
                    )
                    return response.choices[0].message.content
                
                elif self.provider == "gemini":
                    import google.generativeai as genai
                    model = genai.GenerativeModel(
                        model_name=target_model,
                        system_instruction=system_prompt
                    )
                    response = model.generate_content(user_prompt)
                    return response.text
                
                else:
                    raise ValueError(f"Unsupported LLM provider: {self.provider}")
                    
            except Exception as e:
                if "429" in str(e) or "quota" in str(e).lower():
                    wait_time = base_delay * (2 ** attempt) + random.random() * 5
                    print(f"⚠️ Rate limit hit. Retrying in {wait_time:.1f}s...")
                    time.sleep(wait_time)
                elif attempt < max_retries - 1:
                    time.sleep(2)
                else:
                    raise e
        return ""

    def run_full_pipeline(self, jd_text: str, rejected_text: str, selected_text: str, 
                          job_title: str, company_name: str) -> Dict[str, Any]:
        """
        Consolidated Synergetic Run (1 API Call to save quota)
        Performs JD analysis, Gap Analysis, and Feedback Generation in one step.
        """
        from agent_prompts import MASTER_SYSTEM_PROMPT, MASTER_USER_PROMPT_TEMPLATE
        
        print("🧠 Initializing Master Synergetic Agent (Combined for efficiency)...")
        
        user_prompt = MASTER_USER_PROMPT_TEMPLATE.format(
            job_title=job_title,
            company_name=company_name,
            job_description=jd_text,
            rejected_resume=rejected_text,
            selected_resume=selected_text
        )
        
        # We use a single call to handle everything. 
        # This prevents 429 errors by reducing 4 calls -> 1 call.
        master_output = self.call_llm(MASTER_SYSTEM_PROMPT, user_prompt)
        
        # Split the output or just pass the whole thing to relevant sections
        # For simplicity in UI parsing, we'll return structured results
        return {
            "agent2_output": "See Master Report below",
            "agent3_output": master_output,
            "final_feedback": master_output
        }
