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
