# This file aggregates all route modules into one router.
# Right now it's empty -- we'll add routes as we build each feature.
# main.py imports this and registers it under the /api/v1 prefix.

from fastapi import APIRouter

# Create an empty router
api_router = APIRouter()

# Later, when we build each feature, we'll add lines like:
# from app.api.v1 import auth, profile, affordability
# api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# api_router.include_router(profile.router, prefix="/profile", tags=["Profile"])