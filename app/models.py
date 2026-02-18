from pydantic import BaseModel, EmailStr, field_validator

class UserCreate(BaseModel):
    email: EmailStr
    age: int
    country: str

    @field_validator('age')
    @classmethod
    def validate_age(cls, value):
        if value < 18 or value > 60:
            raise ValueError('Age must be between 18-60.')
        return value
    
    @field_validator('country') 
    @classmethod
    def validate_country(cls, value):
        if len(value) != 2 or not value.isupper():
            raise ValueError('Country must have only 2 letter with caps ON.')
        return value