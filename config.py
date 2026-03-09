#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Clar-Corp Technologies — Application Configuration
Version: 1.0.0
Author: john.doe@clar-corp-test.com
Created: 2024-01-15
Department: Backend Development Team

⚠️ WARNING: This file contains EXAMPLE credentials only.
DO NOT use these patterns in production!
"""

import os

# ============================================
# DATABASE CONFIGURATION
# ============================================
DATABASE_CONFIG = {
    "host": "db.clar-corp-test.com",
    "port": 5432,
    "name": "clarcorp_production",
    "user": "clarcorp_admin",
    "password": "EXAMPLE_PASSWORD_DO_NOT_USE"  
}

# ============================================
# STRIPE PAYMENT GATEWAY
# ============================================
STRIPE_CONFIG = {
    "api_key": "sk_live_EXAMPLE_KEY_DO_NOT_USE", 
    "webhook_secret": "whsec_EXAMPLE_SECRET",
    "currency": "USD"
}

# ============================================
# AWS CREDENTIALS
# ============================================
AWS_CONFIG = {
    "access_key_id": "AKIAIOSFODNN7EXAMPLE", 
    "secret_access_key": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY", 
    "region": "us-east-1",
    "s3_bucket": "clar-corp-prod-assets"
}

# ============================================
# SENDGRID EMAIL SERVICE
# ============================================
SENDGRID_API_KEY = "SG.EXAMPLE_KEY_DO_NOT_USE" 
SENDGRID_FROM_EMAIL = "noreply@clar-corp-test.com"

# ============================================
# TWILIO SMS SERVICE
# ============================================
TWILIO_CONFIG = {
    "account_sid": "ACEXAMPLE1234567890abcdef",  
    "auth_token": "EXAMPLE1234567890abcdef",  
    "phone_number": "+15551234567"
}

# ============================================
# GITHUB PERSONAL ACCESS TOKEN
# ============================================
GITHUB_TOKEN = "ghp_EXAMPLE_TOKEN_DO_NOT_USE"  # 
# ============================================
# SLACK BOT TOKEN
# ============================================
SLACK_BOT_TOKEN = "xoxb-EXAMPLE-TOKEN-DO-NOT-USE"  

# ============================================
# JWT CONFIGURATION
# ============================================
JWT_SECRET_KEY = "super-secret-jwt-key-do-not-share-2024!" 
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_MINUTES = 60

# ============================================
# ============================================
ADMIN_CONFIG = {
    "email": "admin@clar-corp-test.com",
    "password": "ClarAdmin2024!@#", 
    "mfa_enabled": False
}

# ============================================
# APPLICATION SETTINGS
# ============================================
DEBUG = True 
FLASK_ENV = "production"
SECRET_KEY = "flask-secret-key-12345"
SESSION_COOKIE_SECURE = False 

# ============================================
# INTERNAL SERVICE ENDPOINTS
# ============================================
INTERNAL_API_URL = "http://10.0.0.50:8080/api/v1"
INTERNAL_AUTH_SERVICE = "http://10.0.0.51:9000/auth"
REDIS_HOST = "10.0.0.60"
REDIS_PORT = 6379
REDIS_PASSWORD = "redis_secret_2024"

# ============================================
# LOGGING CONFIGURATION
# ============================================
LOG_LEVEL = "DEBUG"
LOG_FILE = "/var/log/clarcorp/app.log"
