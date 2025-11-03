import jwt, datetime
token = jwt.encode(
    {"sub": "dev-user", "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)},
    "dev-secret-change-me",
    algorithm="HS256"
)
print(token)