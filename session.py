import asyncio
from pyrogram import Client

API_ID = 12345678  # Tu API_ID
API_HASH = "sjaujwjwh177262"  # Tu API_HASH

async def main():
    async with Client("my_session", api_id=API_ID, api_hash=API_HASH) as app:
        session_string = await app.export_session_string()
        print("\n" + "="*50)
        print("📌 TU SESSION_STRING (copia esto):")
        print("="*50)
        print(session_string)
        print("="*50)
        
        # Guardar en archivo
        with open("session_string.txt", "w") as f:
            f.write(session_string)
        print("\nseesion guardada en 'session_string.txt'")

if __name__ == "__main__":
    asyncio.run(main())