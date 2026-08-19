from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="MegaMart ERP Security API"
)


origins = [
    "https://internal.megamart.com"
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=[
        "Content-Type",
        "X-User-Role"
    ]
)


ROLE_PERMISSIONS = {
    "/api/v1/salary/modify": ["ADMIN", "HR"],
    "/api/v1/system/settings": ["ADMIN"],
    "/api/v1/profile": ["ADMIN", "HR", "STAFF"]
}


@app.middleware("http")
async def role_permission_middleware(
    request: Request,
    call_next
):
    path = request.url.path

    if path in ROLE_PERMISSIONS:
        user_role = request.headers.get("X-User-Role")
        allowed_roles = ROLE_PERMISSIONS[path]

        if user_role not in allowed_roles:
            return JSONResponse(
                status_code=403,
                content={
                    "error": "Permission Denied"
                }
            )

    response = await call_next(request)
    return response

@app.get("/")
def home():
    return {
        "message": "MegaMart ERP API is running"
    }


# API: Chỉ ADMIN và HR
@app.get("/api/v1/salary/modify")
def modify_salary():
    return {
        "message": "You can modify salary"
    }


# API: Chỉ ADMIN
@app.get("/api/v1/system/settings")
def system_settings():
    return {
        "message": "You can access system settings"
    }


# API: ADMIN, HR, STAFF
@app.get("/api/v1/profile")
def get_profile():
    return {
        "message": "You can access your profile"
    }
