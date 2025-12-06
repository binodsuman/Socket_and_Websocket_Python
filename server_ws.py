import asyncio
import websockets
import json

connected_clients = set()

async def handle_client(websocket, path):
    # Add new client
    connected_clients.add(websocket)
    addr = websocket.remote_address
    print(f"[NEW CONNECTION] {addr} connected.")
    
    try:
        async for message in websocket:
            print(f"[{addr}] {message}")

            # Echo back to same client
            await websocket.send(f"Echo: {message}")

    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        connected_clients.remove(websocket)
        print(f"[DISCONNECTED] {addr}")


async def main():
    print("WebSocket server listening on ws://localhost:8080 ...")
    async with websockets.serve(handle_client, "localhost", 8080):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
