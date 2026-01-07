from fastapi import FastAPI

app = FastAPI(debug=True, root_path=ika_knowledge_svc)

# add routers