from supabase import create_client, Client 
import pandas as pd
import os 
import dotenv

# Paste your values here
url = "https://wsshbfgdafshmvywkocz.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Indzc2hiZmdkYWZzaG12eXdrb2N6Iiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1NTcxNDMxNywiZXhwIjoyMDcxMjkwMzE3fQ.UPTcmAr7T0X-XmreU3gASNoV4paXVZq9C32lskKVEGU"

supabase: Client = create_client(url, key)

# Example: select data from a table
data = supabase.table("video_games").select("*").execute()

print(data)
