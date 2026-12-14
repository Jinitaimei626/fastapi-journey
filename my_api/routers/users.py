from my_api.auth_config import creat_access_token, get_password_hash, verify_password
from my_api.database import get_db
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from my_api.models import UsersModel
from my_api.schemas import Token, UserCreate, UserResponse
from sqlalchemy.orm import session
from starlette.concurrency import run_in_threadpool

router = APIRouter(prefix="/users", tags=["用户管理"])


# 注册
@router.post("/register", response_model=UserResponse)
async def register(user: UserCreate, db: session = Depends(get_db)):
    # 查重
    dbuser = db.query(UsersModel).filter(UsersModel.username == user.username).first()
    if dbuser:
        raise HTTPException(status_code=400, detail="用户名已存在")

    # 哈希密码入库
    hashed_pwd = await run_in_threadpool(get_password_hash,user.password)
    new_user = UsersModel(username=user.username, hashed_password=hashed_pwd)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# 登录
@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: session = Depends(get_db)):
    # 查找用户
    db_user = db.query(UsersModel).filter(UsersModel.username == form_data.username).first()
    # 校验密码
    ok = await run_in_threadpool(verify_password,form_data.password,db_user.hashed_password)
    if not db_user or not ok:
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    # 生成token
    access_token = creat_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}
