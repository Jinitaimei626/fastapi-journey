from datetime import UTC, datetime, timedelta

import jwt
from passlib.context import CryptContext

# 密码哈希
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

    # jwt配置


SECRET_KEY = "a;owleirhj2983 np,c Skjxm p9xe2k.['okre0[9wauf0]]"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# 生成token的方法
def creat_access_token(data: dict, expire_delta: timedelta | None = None):
    to_encode = data.copy()  # 浅拷贝后修改
    if expire_delta:  # 加上过期时间
        expire = datetime.now(UTC) + expire_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})  # 过期时间加入data

    encode_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)  # 加密
    return encode_jwt
