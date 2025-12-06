import asyncio
import websockets
import json

# Keep track of connected users
online_users = {}   # username -> websocket

async def notify_users():
    """Broadcast the list of online users to all."""
    user_list = list(online_users.keys())
    msg = json.dumps({"type": "users", "users": user_list})
    
    await asyncio.gather(*(ws.send(msg) for ws in online_users.values()))

async def handle_client(ws, path):
    global online_users

    # STEP 1 — Receive username
    username = await ws.recv()
    username_data = json.loads(username)

    if username_data["type"] != "join":
        await ws.close()
        return

    username = username_data["username"]
    print(f"[JOIN] {username}")

    # Save connection
    online_users[username] = ws

    # Broadcast updated user list
    await notify_users()

    try:
        while True:
            raw_msg = await ws.recv()
            data = json.loads(raw_msg)

            if data["type"] == "private":
                sender = data["from"]
                receiver = data["to"]
                msg = data["message"]

                print(f"[PRIVATE] {sender} → {receiver}: {msg}")

                # Send to receiver if online
                if receiver in online_users:
                    await online_users[receiver].send(json.dumps({
                        "type": "private",
                        "from": sender,
                        "message": msg
                    }))

                # Also echo to sender's UI
                await ws.send(json.dumps({
                    "type": "private",
                    "from": sender,
                    "to": receiver,
                    "message": msg
                }))

    except:
        print(f"[DISCONNECT] {username}")
    finally:
        # Remove user
        if username in online_users:
            del online_users[username]
            await notify_users()

# Start server
print("WhatsApp-like server running on ws://localhost:8080")
asyncio.get_event_loop().run_until_complete(
    websockets.serve(handle_client, "localhost", 8080)
)
asyncio.get_event_loop().run_forever()
