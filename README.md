# Rag_Agent_AI_project
First AI project 


ollama 
install command
curl -fsSL https://ollama.com/install.sh | sh


ollama -v

ollama serve
![alt text](image.png)


LLM download 

ollama run model:param
ollama run qwen3:4b

ollama run qwen3.5:2b --> smallest potimal size 
/bye to stop converstaion with LLM

Thinking process
![alt text](image-1.png)


SHA digest 
manifest files
models has weights in the system stored 
parameters are also stored in the files and configurayion files 

ls  ~/.ollama/models/blobs/
![alt text](image-2.png)
files stored in the form of hash  
when we download a model , ollama calculates the hash.Compares already stored and confirms there is no corruption.
comman config files between models , single storage insteda of multiple copied 
 Content Addressable Storage principle used internally used by Git , Docker , HuggingFace , etc
 

 Virtual env to create 
 python3 -m venv .venv 

 to activate 
 source .venv/bin/activate


OpenAPI standard API
https://developers.openai.com/api/reference/resources/chat




## Role types to be used 
![alt text](image-3.png)
role decides who is speaking 



ps aux | grep llama-server

ollama show qwen3.5:2b

## LLMs are stateless 
For LLM every new message is completely a new message without any hint of the last conversation or message. Claude / ChatGPT sends the entire message history with the new message / query. But what about the context window limit ???
LLMs cannot read unlimited text at once. Every model has max size of text it can look at in one call.
<img width="1456" height="982" alt="image" src="https://github.com/user-attachments/assets/d4aa283f-5491-443d-8c82-ce717453c8e5" />




### Several techniques  
1. Trucation/ Sliding window
2. summarization
3. /compact
4. RAG

   


The agent is context aware now. Because we have history and we keep on appending the history 
![alt text](image-4.png)

Tool calling working fine 
![alt text](image-5.png)


There can be 2 types of tool calling like 
Chained tool calling or parallel tool calling


problems that can occur during tools calling 
A. What if there is a problem in LLM and it indieintely calls tool. 
B. If some tool is unavailable and gives exception we need to pass proper response to LLM regarding exception. 


Current flow
<img width="542" height="305" alt="image" src="https://github.com/user-attachments/assets/2272b7d4-2cdf-46d9-9bc0-ba48a6399271" />


