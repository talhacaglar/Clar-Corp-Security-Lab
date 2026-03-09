#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Clar-Corp Technologies — Application Configuration
Version: 1.0.0
Author: john.doe@clar-corp-test.com
Created: 2024-01-15
Department: Backend Development Team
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
    "password": "ClarC0rp_Pr0d_2024!Secure" 

# ============================================
# STRIPE PAYMENT GATEWAY
# ============================================
STRIPE_CONFIG = {
    "api_key": "sk_live_51HG4example1234567890abcdef",  
    "webhook_secret": "whsec_1234567890abcdef",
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
SENDGRID_API_KEY = "SG.abcdefghijklmnop.qrstuvwxyz123456789"
SENDGRID_FROM_EMAIL = "noreply@clar-corp-test.com"

# ============================================
# TWILIO SMS SERVICE
# ============================================
TWILIO_CONFIG = {
    "account_sid": "AC1234567890abcdef1234567890abcdef",
    "auth_token": "1234567890abcdef1234567890abcdef",
    "phone_number": "+15551234567"
}

# ============================================
# GITHUB PERSONAL ACCESS TOKEN
# ============================================
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"

# ============================================
# SLACK BOT TOKEN
# ============================================
SLACK_BOT_TOKEN = "xoxb-123456789012-1234567890123-AbCdEfGhIjKlMnOpQrStUvWx"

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
