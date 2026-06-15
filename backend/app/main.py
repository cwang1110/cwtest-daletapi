from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.auth import authenticate, create_token, require_user
from app.chat import answer_chat_message
from app.config import Settings, get_settings
from app.dalet import DaletClient
from app.database import init_database, save_chat_message

app = FastAPI(title="Dalet Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    answer: str


@app.on_event("startup")
def startup() -> None:
    settings = get_settings()
    init_database(settings.database_url)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/auth/login", response_model=LoginResponse)
def login(payload: LoginRequest, settings: Settings = Depends(get_settings)) -> LoginResponse:
    if not authenticate(payload.email, payload.password, settings):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    return LoginResponse(access_token=create_token(payload.email, settings))


@app.post("/chat", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    user: dict = Depends(require_user),
    settings: Settings = Depends(get_settings),
) -> ChatResponse:
    user_email = str(user["sub"])
    save_chat_message(settings.database_url, user_email, "user", payload.message)

    dalet_client = DaletClient(
        endpoint=settings.dalet_graphql_endpoint,
        api_key=settings.dalet_api_key,
        api_key_header=settings.dalet_api_key_header,
        api_key_prefix=settings.dalet_api_key_prefix,
    )
    answer = await answer_chat_message(payload.message, dalet_client)
    save_chat_message(settings.database_url, user_email, "assistant", answer)

    return ChatResponse(answer=answer)
