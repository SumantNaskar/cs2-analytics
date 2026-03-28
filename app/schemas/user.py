from pydantic import BaseModel, EmailStr, field_validator, Field

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(pattern=r"^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$")
    confirm_password: str

    @field_validator("confirm_password")
    def password_match(cls, value, info):
        password = info.data.get("password")

        if password and value != password:
            raise ValueError("Password do not match")
        
        return value
    
