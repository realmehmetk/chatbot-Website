/**
 * Application Configuration
 * 
 * This file contains environment-specific variables.
 * It should be loaded before the main application scripts.
 */

window.APP_CONFIG = {
    // PocketBase API URL
    // Development: http://127.0.0.1:8090
    // Production: Update this to your deployed PocketBase URL
    API_URL: "http://127.0.0.1:8090",

    // AI Chatbot API URL (FastAPI backend)
    // Development: http://127.0.0.1:8000
    // Production: Update this to your deployed chatbot API URL
    CHATBOT_API_URL: "http://127.0.0.1:8000"
};
