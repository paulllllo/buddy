#!/usr/bin/env python3
"""
Run script for the Onboarding-as-a-Service backend
"""
import uvicorn
from app.main import app

import utils.transport
import utils.session
if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 